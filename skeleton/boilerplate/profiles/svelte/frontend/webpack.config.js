
import fs from "node:fs";

import path from "node:path";

import HtmlWebpackPlugin from "html-webpack-plugin";

import TsconfigPathsPlugin from "tsconfig-paths-webpack-plugin";

import CopyWebpackPlugin from "copy-webpack-plugin";

export default (env = {}) => {

    if (!env.config) {
        throw new Error(
            "Missing Webpack config!"
        );
    }

    const config = JSON.parse(
        fs.readFileSync(
            path.resolve(
                env.config
            ), "utf-8",
        ),
    );

    const mode = {
        development: "development",
        production: "production",
        preview: "production",
    }[config.mode] ?? "none";
        
    const root = path.resolve(config.cwd ?? process.cwd());

    const frontend = path.resolve(root, config.dir);

    console.log("Starting webpack server ...");

    return {

        mode: mode, 

        entry: path.resolve(
            frontend,
            config.lib.src,
            config.lib.main,
        ),

        output: {
            path: path.resolve(
                frontend,
                config.build.outdir,
            ),
            filename: "bundle.js",
            publicPath: "/",
            clean: true,
        },

        resolve: {
            extensions: [ ".svelte", ".tsx", ".ts", ".jsx", ".js", ".mjs", ],

            mainFields: [
                "svelte",
                "browser",
                "...",
            ],

            conditionNames: [
                "svelte",
                "browser",
                "...",
            ],

            plugins: [
                new TsconfigPathsPlugin(
                    {
                        configFile: path.resolve(
                            frontend,
                            config.tsconfig,
                        ),
                    }
                ),
            ],
        },

        module: {
            rules: [

                // Svelte 5 TypeScript components
                {
                    test: /\.svelte\.ts$/,
                    use: [
                        "svelte-loader",
                        {
                            loader: "ts-loader",
                            options: {
                                transpileOnly: true,
                                compilerOptions: {
                                    noEmit: false,
                                },
                            },
                        },
                    ],
                },

                // Ordinary TypeScript / TSX
                {
                    test: /(?<!\.svelte)\.tsx?$/,
                    exclude: [
                        /node_modules/,
                        path.resolve(
                            frontend,
                            config.build.outdir
                        ),
                    ],
                    use: {
                        loader: "ts-loader",
                        options: {
                            transpileOnly: true,
                            compilerOptions: {
                                noEmit: false,
                            },
                        },
                    },
                },

                // Svelte components
                {
                    test: /\.(svelte|svelte\.js)$/,
                    use: "svelte-loader",
                },

                // Svelte runtime ESM resolution
                {
                    test: /node_modules[\\/]svelte[\\/].*\.mjs$/,
                    resolve: {
                        fullySpecified: false,
                    },
                },

                // CSS modules
                {
                    test: /\.module\.css$/,
                    use: [
                        "style-loader",
                        {
                            loader: "css-loader",
                            options: {
                                modules: {
                                    localIdentName: "[local]__[hash:base64:5]",
                                },
                                esModule: false,
                            },
                        },
                    ],
                },

                // Ordinary CSS
                {
                    test: /\.css$/,
                    exclude: /\.module\.css$/,
                    use: [
                        "style-loader",
                        "css-loader",
                    ],
                },

                // Images
                {
                    test: /\.(png|jpg|jpeg|ico|gif)$/i,
                    type: "asset/resource",
                    generator: {
                        filename: "[path][name][ext]",
                    },
                },

                // Fonts
                {
                    test: /\.(woff2?|eot|ttf|otf)$/i,
                    type: "asset/resource",
                    generator: {
                        filename: "[path][name][ext]",
                    },
                },

                // SVG
                {
                    test: /\.svg$/i,
                    type: "asset/resource",
                    generator: {
                        filename: "[path][name][ext]",
                    },
                },
            ],
        },

        plugins: [

            new HtmlWebpackPlugin(
                {
                    template: path.resolve(
                        frontend,
                        config.lib.src,
                        `${config.lib.index}.html`,
                    ),
                }
            ),

            new CopyWebpackPlugin(
                {
                    patterns: [
                        {
                            from: path.resolve(
                                frontend,
                                config.lib.src,
                                config.lib.static,
                            ),

                            // conditionally, copy to dist
                            to: config.lib.static,
                            noErrorOnMissing: true,
                        },
                    ],
                }
            ),
        ],

        cache: {
            type: "filesystem",
        },

        devServer: {

            // devtool: "cheap-module-source-map",
            // devtool: "source-map", // prod

            hot: true,

            open: false,
            
            historyApiFallback: true,

            client: {

                overlay: {
                    errors: true,
                    warnings: true,
                    runtimeErrors: true
                },
            },

            static: {
                            
                directory: path.resolve(
                    frontend,
                    config.lib.src,
                    config.lib.static,
                ),
                
                publicPath: `/${config.lib.static}`,
            },

            host: config.network.host,
            port: Number(config.network.port),
        },
    };
};
