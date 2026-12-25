import {
  LuAward,
  LuBookOpen,
  LuBriefcase,
  LuCalculator,
  LuChartColumn,
  LuClock,
  LuCompass,
  LuFileCheck2,
  LuGraduationCap,
  LuHouse,
  LuInfo,
  LuLayers,
  LuMail,
  LuMenu,
  LuPlay,
  LuRocket,
  LuRoute,
  LuShield,
  LuShuffle,
  LuStar,
  LuTarget,
  LuTrophy,
  LuUser,
  LuUsers,
  LuBookmark,
} from "react-icons/lu";
import type { NavIconName } from "../../config/navigation";

interface NavIconProps {
  name: NavIconName;
  className?: string;
}

export function NavIcon({ name, className = "nav-icon" }: NavIconProps) {
  const props = { className, "aria-hidden": true as const };

  switch (name) {
    case "home":
      return <LuHouse {...props} />;
    case "route":
      return <LuRoute {...props} />;
    case "compass":
      return <LuCompass {...props} />;
    case "bookmark":
      return <LuBookmark {...props} />;
    case "award":
      return <LuAward {...props} />;
    case "trophy":
      return <LuTrophy {...props} />;
    case "star":
      return <LuStar {...props} />;
    case "rocket":
      return <LuRocket {...props} />;
    case "book":
      return <LuBookOpen {...props} />;
    case "calculator":
      return <LuCalculator {...props} />;
    case "layers":
      return <LuLayers {...props} />;
    case "shuffle":
      return <LuShuffle {...props} />;
    case "target":
      return <LuTarget {...props} />;
    case "graduation":
      return <LuGraduationCap {...props} />;
    case "fileCheck":
      return <LuFileCheck2 {...props} />;
    case "briefcase":
      return <LuBriefcase {...props} />;
    case "clock":
      return <LuClock {...props} />;
    case "play":
      return <LuPlay {...props} />;
    case "users":
      return <LuUsers {...props} />;
    case "barChart":
      return <LuChartColumn {...props} />;
    case "user":
      return <LuUser {...props} />;
    case "info":
      return <LuInfo {...props} />;
    case "mail":
      return <LuMail {...props} />;
    case "shield":
      return <LuShield {...props} />;
    case "menu":
    default:
      return <LuMenu {...props} />;
  }
}
