/**
 * Utility helpers for Chennai TechMap
 */

const COLORS = [
    '#4f46e5', // indigo
    '#7c3aed', // violet
    '#0ea5e9', // sky
    '#10b981', // emerald
    '#f59e0b', // amber
    '#ef4444', // red
    '#ec4899', // pink
    '#06b6d4', // cyan
];

/**
 * Get a deterministic color for a company based on its id.
 */
export function getCompanyColor(id) {
    return COLORS[(id - 1) % COLORS.length];
}

/**
 * Extract up to 2 initials from a company name.
 */
export function getInitials(name) {
    return name
        .split(' ')
        .filter((w) => w.length > 0)
        .slice(0, 2)
        .map((w) => w[0].toUpperCase())
        .join('');
}
