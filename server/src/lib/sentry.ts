import * as Sentry from "@sentry/node";
import { env } from "../config/env.js";

let initialized = false;

export function isSentryEnabled(): boolean {
  return initialized;
}

export function initSentry(): boolean {
  if (initialized) return true;
  if (!env.sentryDsn) {
    return false;
  }

  Sentry.init({
    dsn: env.sentryDsn,
    environment: env.appEnv,
    tracesSampleRate: env.appEnv === "production" ? 0.1 : 0,
    beforeSend(event) {
      if (event.request) {
        if (event.request.headers) {
          delete event.request.headers.authorization;
          delete event.request.headers.cookie;
          delete event.request.headers["set-cookie"];
          delete event.request.headers["x-forwarded-for"];
        }
        if (typeof event.request.url === "string") {
          event.request.url = event.request.url.split(/[?#]/)[0];
        }
        delete event.request.cookies;
        delete event.request.query_string;
      }
      if (event.user) {
        delete event.user.email;
        delete event.user.ip_address;
        delete event.user.username;
      }
      return event;
    },
  });

  initialized = true;
  return true;
}

export interface ServerExceptionContext {
  requestId?: string;
  method?: string;
  path?: string;
  status?: number;
}

export function captureServerException(
  error: unknown,
  context?: ServerExceptionContext
): void {
  if (!initialized) return;

  Sentry.withScope((scope) => {
    if (context?.requestId) {
      scope.setTag("requestId", context.requestId);
    }
    if (context?.method) {
      scope.setTag("http.method", context.method);
    }
    if (context?.path) {
      scope.setTag("http.route", context.path);
    }
    if (typeof context?.status === "number") {
      scope.setTag("http.status_code", String(context.status));
    }
    Sentry.captureException(error);
  });
}
