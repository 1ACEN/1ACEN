"""One public, asynchronous game. Bind every move link to its exact position."""
from pathlib import Path
from hashlib import sha256
from urllib.parse import quote
import json,os,re
import chess,chess.svg
from design import save

def state(board,round_id):
    return sha256(f'{round_id}/{board.fen()}'.encode()).hexdigest()[:12]

def apply(board,round_id,title):
    match=re.fullmatch(r'Chess ([0-9a-f]{12}) ([a-h][1-8][a-h][1-8][qrbn]?|restart)',title)
    if not match or match[1]!=state(board,round_id): return False
    if board.is_game_over(claim_draw=True):
        if match[2]!='restart':return False
        board.reset()
    else:
        if match[2]=='restart':return False
        move=chess.Move.from_uci(match[2])
        if move not in board.legal_moves:return False
        board.push(move)
    return True

def render(board,round_id):
    last=board.peek() if board.move_stack else None
    svg=chess.svg.board(board,lastmove=last,size=480,colors={'square light':'#ded7fd','square dark':'#40366c','square light lastmove':'#ffe1b6','square dark lastmove':'#ad659a','margin':'#000000','coord':'#fff4ed'})
    svg=svg.replace('<svg ', '<svg x="240" y="16" ', 1)
    save('chess',512,svg)
    def link(move,txt):
        title=quote('Chess '+state(board,round_id)+' '+move)
        return f'[{txt}](https://github.com/1ACEN/1ACEN/issues/new?title={title}&body=Play%20this%20move.)'
    if board.is_game_over(claim_draw=True):
        prompt='Result **'+board.result(claim_draw=True)+'** · '+link('restart','Start another game')
    else:
        prompt='**'+('White' if board.turn else 'Black')+' to move** · Select a move, then submit the prefilled public issue. Refresh after the action finishes.\n\n'
        groups={}
        for m in sorted(board.legal_moves,key=lambda m:m.uci()):
            groups.setdefault(chess.square_name(m.from_square),[]).append(link(m.uci(),board.san(m)))
        prompt+='\n'.join('- **'+k+'**  '+ ' · '.join(v) for k,v in groups.items())
    Path('moves.md').write_text(prompt)

if __name__=='__main__':
    path=Path('game.json')
    data=json.loads(path.read_text()) if path.exists() else {'round':1,'moves':[]}
    board=chess.Board()
    for move in data['moves']: board.push_uci(move)
    if os.getenv('GITHUB_EVENT_NAME')=='issues':
        title=json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_text())['issue']['title']
        if not apply(board,data['round'],title): raise SystemExit(0)
        if not board.move_stack:data['round']+=1
        data['moves']=[m.uci() for m in board.move_stack]
    path.write_text(json.dumps(data)+'\n')
    render(board,data['round'])

