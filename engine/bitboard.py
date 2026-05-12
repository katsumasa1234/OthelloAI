BLACK = 1
WHITE = -1

class BitBoard:
    def __init__(self):
        self.black = 0x0000000810000000
        self.white = 0x0000001008000000
        self.current_player = BLACK
    
    """
    石があるか確認
    pos: 0-63の位置
    """
    def get_piece(self, pos):
        mask = 1 << pos

        if self.black & mask:
            return BLACK
        
        if self.white & mask:
            return WHITE
        
        return 0
    
    """
    表示関数
    """
    def display(self):
        for y in range(8):
            row = []

            for x in range(8):
                pos = y * 8 + x
                piece = self.get_piece(pos)

                if piece == BLACK:
                    row.append("B")
                elif piece == WHITE:
                    row.append("W")
                else:
                    row.append(".")
            
            print(" ".join(row))