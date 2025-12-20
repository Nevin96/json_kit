import argparse
import uvicorn
from engine import InMemoryDB
from main import app,set_db

def main():
    parser = argparse.ArgumentParser(prog='jnok',description='jnok - JSON API kit')
    sub_parsers = parser.add_subparsers(dest='command')

    serve = sub_parsers.add_parser('serve',help='start jnok server')
    serve.add_argument('--db',default='db.json',help='database connection')
    serve.add_argument('--port',type=int,default=8000,help='Port number')
    serve.add_argument('--host',default='127.0.0.1',help='Host number')
    args = parser.parse_args()
    if args.command == 'serve':
        db= InMemoryDB(args.db)
        set_db(db)

        uvicorn.run(
            app,
            host=args.host,
            port= args.port,
            reload=False
        )
    else:
        parser.print_help()

if __name__ == '__main__':
    main()