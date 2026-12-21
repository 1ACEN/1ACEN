from game import *
b=chess.Board()
def title(m):return 'Chess '+state(b,1)+' '+m
old=title('e2e4')
assert not apply(b,1,title('e2e5'))
assert not apply(b,1,title('restart'))
assert not apply(b,1,title('e2e4')+'; echo')
for move in ['f2f3','e7e5','g2g4','d8h4']:
    assert apply(b,1,title(move))
assert b.is_checkmate()
assert not apply(b,1,old)
assert apply(b,1,title('restart'))
assert not apply(b,2,old)
