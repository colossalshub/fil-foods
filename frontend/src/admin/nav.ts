import type { EdgeInsets } from 'react-native-safe-area-context';
import type { Palette } from './theme';

export type StaffNav = {
  navigate: (name: string, params?: object) => void;
  goBack: () => void;
  reset: (state: { index: number; routes: { name: string; params?: object }[] }) => void;
  canGoBack: () => boolean;
  getParent: () => StaffNav | undefined;
  getState: () => { routeNames?: string[] };
  dispatch: (action: unknown) => void;
  addListener: (
    event: 'beforeRemove',
    callback: (event: { preventDefault: () => void; data: { action: unknown } }) => void,
  ) => () => void;
  setOptions: (options: object) => void;
};

export type ScreenProps<P extends object = Record<string, never>> = {
  navigation: StaffNav;
  route: { params?: P; name?: string };
};

export function openRoot(navigation: StaffNav, name: string, params?: object) {
  let current: StaffNav | undefined = navigation;
  let found: StaffNav | undefined;
  while (current) {
    const names = current.getState?.()?.routeNames ?? [];
    if (names.includes(name)) found = current;
    current = current.getParent?.();
  }
  found?.navigate(name, params);
}

export function resetStaff(
  navigation: StaffNav,
  state: { index: number; routes: { name: string; params?: object }[] },
) {
  let current: StaffNav | undefined = navigation;
  let found: StaffNav | undefined;
  while (current) {
    const names = current.getState?.()?.routeNames ?? [];
    if (names.includes('StaffLogin')) found = current;
    current = current.getParent?.();
  }
  (found ?? navigation).reset(state);
}

export function tabBarStyle(insets: EdgeInsets, colors: Palette) {
  return {
    backgroundColor: colors.card,
    borderTopColor: colors.border,
    borderTopWidth: 1,
    height: 64 + insets.bottom,
    paddingBottom: insets.bottom,
    paddingTop: 6,
  };
}

const STAFF_ROLES = ['admin', 'dietitian', 'kitchen', 'delivery'] as const;

export function isStaffRole(value: string | null | undefined): value is (typeof STAFF_ROLES)[number] {
  return !!value && (STAFF_ROLES as readonly string[]).includes(value);
}

/** Where each role lands after sign-in: Admin has its own tabs; the other roles share RoleApp. */
export function homeRouteFor(role: string) {
  if (role === 'admin') return 'AdminApp';
  return 'RoleApp';
}

/**
 * A sign-in opens that role's home only when the account matches the panel that was chosen.
 * Kitchen + a Delivery email (or any other mismatch) goes back to Select Your Role, never Admin.
 */
export function loginDestination(panel: string | null | undefined, accountRole: string) {
  if (!isStaffRole(panel) || panel !== accountRole) return 'RoleSelect';
  return homeRouteFor(accountRole);
}
