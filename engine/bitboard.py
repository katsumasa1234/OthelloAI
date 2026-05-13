BLACK = 1
WHITE = -1
EMPTY = 0

class BitBoard:
    DIRECTIONS = [1, -1, 8, -8, 7, -7, 9, -9]

    def __init__(self):
        self.black = 0x0000000810000000
        self.white = 0x0000001008000000
        self.current_player = BLACK
    
    """
    石があるか確認
    pos: 0-63の位置
    """
    def get_piece(self, pos):
        if pos < 0 or pos >= 64:
            return EMPTY

        mask = 1 << pos

        if self.black & mask:
            return BLACK
        
        if self.white & mask:
            return WHITE
        
        return EMPTY
    
    def shift_bit(self, x, shift):
        # 右
        if shift == 1:
            return (x & 0x7F7F7F7F7F7F7F7F) << 1

        # 左
        if shift == -1:
            return (x & 0xFEFEFEFEFEFEFEFE) >> 1

        # 下
        if shift == 8:
            return (x << 8) & 0xFFFFFFFFFFFFFFFF

        # 上
        if shift == -8:
            return x >> 8

        # 右下
        if shift == 9:
            return ((x & 0x7F7F7F7F7F7F7F7F) << 9) & 0xFFFFFFFFFFFFFFFF

        # 左上
        if shift == -9:
            return (x & 0xFEFEFEFEFEFEFEFE) >> 9

        # 左下
        if shift == 7:
            return ((x & 0xFEFEFEFEFEFEFEFE) << 7) & 0xFFFFFFFFFFFFFFFF

        # 右上
        if shift == -7:
            return (x & 0x7F7F7F7F7F7F7F7F) >> 7

        return 0
    
    """
    表示関数
    marked_pos: 強調表示する位置のリスト
    """
    def display(self, marked_pos = []):
        for y in range(8):
            row = []

            for x in range(8):
                pos = y * 8 + x
                piece = self.get_piece(pos)

                if pos in marked_pos:
                    if piece == BLACK:
                        row.append("B")
                    elif piece == WHITE:
                        row.append("W")
                    else:
                        row.append("O")
                else:
                    if piece == BLACK:
                        row.append("b")
                    elif piece == WHITE:
                        row.append("w")
                    else:
                        row.append(".")
            
            print(" ".join(row))
    
    """
    盤面の範囲内か確認
    """
    def in_bounds(self, x, y):
        return 0 <= x < 8 and 0 <= y < 8
    
    def get_flips(self, move, player=None):
        if player is None:
            player = self.current_player

        me = self.black if player == BLACK else self.white
        opp = self.white if player == BLACK else self.black

        move_bit = 1 << move
        flips = 0

        for shift in self.DIRECTIONS:

            mask = 0
            x = move_bit

            while True:
                x = self.shift_bit(x, shift)

                if x == 0:
                    break
                
                if (x & opp) > 0:
                    mask |= x
                    continue
                
                if (x & me) > 0:
                    flips |= mask
                    break

                break

        return flips


    """
    合法手の取得
    """
    def get_legal_moves(self, player=None):
        moves = []

        for i in range(64):
            flips = self.get_flips(i, player)
            if self.get_piece(i) == EMPTY and flips > 0:
                moves.append(i)

        return moves
    
    """
    合法手か確認
    """
    def is_legal_move(self, move, player=None):
        return move in self.get_legal_moves(player)
    
    """
    石を置く
    """
    def set_piece(self, pos, player=None):
        if player is None:
            player = self.current_player
        
        mask = 1 << pos

        self.black &= ~mask
        self.white &= ~mask

        if player == BLACK:
            self.black |= mask
        elif player == WHITE:
            self.white |= mask

    """
    手を適用
    """
    def apply_move(self, move, player=None):
        if player is None:
            player = self.current_player
        
        if not self.is_legal_move(move, player):
            raise ValueError("Illegal move")
        
        move_bit = 1 << move

        flips = self.get_flips(move, player)

        if player == 1:
            self.black ^= move_bit | flips
            self.white ^= flips
        else:
            self.white ^= move_bit | flips
            self.black ^= flips
        
        self.current_player *= -1

    """
    合法手があるかを確認
    """
    def has_legal_moves(self, player=None):
        if player is None:
            player = self.current_player
        return len(self.get_legal_moves(player)) > 0

    """
    ゲームオーバーか確認
    """
    def is_game_over(self):
        return not self.has_legal_moves(BLACK) and not self.has_legal_moves(WHITE)
    
    """
    石が多いほうを返す関数
    """
    def get_winner(self):
        black_count = bin(self.black).count("1")
        white_count = bin(self.white).count("1")

        if black_count > white_count:
            return BLACK
        elif white_count > black_count:
            return WHITE
        else:
            return EMPTY

    def copy(self):
        new_board = BitBoard()

        new_board.black = self.black
        new_board.white = self.white
        new_board.current_player = self.current_player

        return new_board
