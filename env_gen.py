#!/usr/bin/env python3
""".env template generator with documentation."""
import sys
TEMPLATES={"web":{"PORT":"8080","HOST":"0.0.0.0","NODE_ENV":"development","LOG_LEVEL":"debug"},
"db":{"DB_HOST":"localhost","DB_PORT":"5432","DB_NAME":"mydb","DB_USER":"admin","DB_PASSWORD":"changeme"},
"auth":{"JWT_SECRET":"changeme","JWT_EXPIRY":"3600","SESSION_SECRET":"changeme"},
"aws":{"AWS_REGION":"us-east-1","AWS_ACCESS_KEY_ID":"","AWS_SECRET_ACCESS_KEY":"","S3_BUCKET":""},
"redis":{"REDIS_HOST":"localhost","REDIS_PORT":"6379","REDIS_PASSWORD":""}}
def cli():
    if len(sys.argv)<2: print("Usage: env_gen <template> [template2...]\n  Available:",list(TEMPLATES.keys())); sys.exit(1)
    print("# Auto-generated .env file")
    for t in sys.argv[1:]:
        if t in TEMPLATES:
            print(f"\n# {t.upper()}")
            for k,v in TEMPLATES[t].items(): print(f"{k}={v}")
if __name__=="__main__": cli()
