// @ts-check
import {themes as prismThemes} from 'prism-react-renderer';
import remarkMath from 'remark-math';
import rehypeKatex from 'rehype-katex';

/** @type {import('@docusaurus/types').Config} */
const config = {
  title: 'Data Structures and Algorithms in Python',
  tagline:
    'A Python edition of the Seneca College Data Structures and Algorithms notes',
  favicon: 'img/favicon.ico',

  future: {
    v4: true,
  },

  url: 'https://kabir-narula.github.io',
  baseUrl: '/python-data-structures-and-algorithms/',
  organizationName: 'Kabir-Narula',
  projectName: 'python-data-structures-and-algorithms',
  trailingSlash: true,

  onBrokenLinks: 'throw',
  markdown: {
    format: 'detect',
    // The notes use the older ":::info Title" form. Docusaurus 3.10 only
    // treats a title as a title when it is written ":::info[Title]".
    mdx1Compat: {
      admonitions: true,
    },
    hooks: {
      onBrokenMarkdownLinks: 'warn',
      onBrokenMarkdownImages: 'warn',
    },
  },

  i18n: {
    defaultLocale: 'en',
    locales: ['en'],
  },

  presets: [
    [
      'classic',
      /** @type {import('@docusaurus/preset-classic').Options} */
      ({
        docs: {
          routeBasePath: '/',
          sidebarPath: './sidebars.js',
          remarkPlugins: [remarkMath],
          rehypePlugins: [rehypeKatex],
          showLastUpdateTime: false,
        },
        blog: false,
        theme: {
          customCss: './src/css/custom.css',
        },
      }),
    ],
  ],

  themes: [
    [
      '@easyops-cn/docusaurus-search-local',
      /** @type {import("@easyops-cn/docusaurus-search-local").PluginOptions} */
      ({
        hashed: true,
        docsRouteBasePath: '/',
        indexBlog: false,
        highlightSearchTermsOnTargetPage: true,
      }),
    ],
  ],

  stylesheets: [
    {
      href: 'https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&family=Source+Sans+3:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;0,8..60,700;1,8..60,400&display=swap',
      type: 'text/css',
    },
    {
      href: 'https://cdn.jsdelivr.net/npm/katex@0.16.22/dist/katex.min.css',
      type: 'text/css',
      crossorigin: 'anonymous',
    },
  ],

  themeConfig:
    /** @type {import('@docusaurus/preset-classic').ThemeConfig} */
    ({
      colorMode: {
        respectPrefersColorScheme: true,
      },
      docs: {
        sidebar: {
          hideable: true,
        },
      },
      navbar: {
        title: 'DSA in Python',
        logo: {
          alt: 'Data Structures and Algorithms in Python',
          src: 'img/logo.svg',
        },
        items: [
          {
            href: 'https://seneca-ictoer.github.io/data-structures-and-algorithms/',
            label: 'Original notes',
            position: 'right',
          },
          {
            href: 'https://github.com/Kabir-Narula/python-data-structures-and-algorithms',
            label: 'Code',
            position: 'right',
          },
        ],
      },
      footer: {
        style: 'dark',
        links: [
          {
            title: 'Notes',
            items: [
              {label: 'Start here', to: '/'},
              {label: 'Python basics', to: '/A-Python/intro-to-python'},
              {label: 'Runnable code', href: 'https://github.com/Kabir-Narula/python-data-structures-and-algorithms/tree/master/code'},
            ],
          },
          {
            title: 'Source',
            items: [
              {label: 'Original Seneca notes', href: 'https://seneca-ictoer.github.io/data-structures-and-algorithms/'},
              {label: 'CC BY 2.5 Canada', href: 'https://creativecommons.org/licenses/by/2.5/ca/'},
            ],
          },
        ],
        copyright: `A Python edition of <a href="https://seneca-ictoer.github.io/data-structures-and-algorithms/">Data Structures and Algorithms</a> by Catherine Leung and Seneca College. © 2022 Catherine Leung and Seneca College, licensed under <a href="https://creativecommons.org/licenses/by/2.5/ca/">CC BY 2.5 Canada</a>.`,
      },
      tableOfContents: {
        minHeadingLevel: 2,
        maxHeadingLevel: 4,
      },
      prism: {
        theme: prismThemes.oneLight,
        darkTheme: prismThemes.oneDark,
        additionalLanguages: ['python', 'bash'],
      },
    }),
};

export default config;
