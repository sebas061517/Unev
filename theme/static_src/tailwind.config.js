/**
 * Tailwind configuration for the `theme` app.
 * Paths are relative to `theme/static_src`.
 */
module.exports = {
    content: [
        // Templates inside the theme app
        '../templates/**/*.html',

        // Project-level templates
        '../../templates/**/*.html',

        // Templates in other Django apps
        '../../**/templates/**/*.html',

        // Optional: include JS/TS files if they contain Tailwind classes
        // '../../**/*.js',
        // '../../**/*.tsx',
    ],
    theme: {
        extend: {},
    },
    plugins: [
        require('@tailwindcss/forms'),
        require('@tailwindcss/typography'),
        require('@tailwindcss/aspect-ratio'),
    ],
};







