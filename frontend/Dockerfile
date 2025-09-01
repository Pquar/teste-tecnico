# Use Node.js 18 Alpine image
FROM node:18-alpine

# Set working directory
WORKDIR /app

# Create a non-root user first
RUN addgroup -g 1001 -S nodejs \
    && adduser -S nextjs -u 1001

# Copy package.json and package-lock.json (if available)
COPY --chown=nextjs:nodejs package*.json ./

# Install dependencies
RUN npm ci

# Copy project files and change ownership
COPY --chown=nextjs:nodejs . .

# Create .next directory with proper permissions (in the root where Next.js expects it)
RUN mkdir -p .next && chown -R nextjs:nodejs .next

# Switch to non-root user
USER nextjs

# Expose port
EXPOSE 3000

# Set environment to development for hot reload
ENV NODE_ENV=development

# Start the application in development mode
CMD ["npm", "run", "dev"]
