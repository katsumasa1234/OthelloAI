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


    def legal_l(self, player_bit, op_masked_bit, blank_bit, shift):
        """左方向にシフトして合法手を探索"""

        tmp = (player_bit << shift) & op_masked_bit
        for _ in range(6):
            tmp |= (tmp << shift) & op_masked_bit
        legal_bit = (tmp << shift) & blank_bit
        return legal_bit

    def legal_r(self, player_bit, op_masked_bit, blank_bit, shift):
        """右方向にシフトして合法手を探索"""

        tmp = (player_bit >> shift) & op_masked_bit
        for _ in range(6):
            tmp |= (tmp >> shift) & op_masked_bit
        legal_bit = (tmp >> shift) & blank_bit
        return legal_bit

    def get_op_masked_bit(self, opponent_bit):
        """端と端がプログラム上つながるので、maskを設定"""

        horizontal_mask = 0x7e7e7e7e7e7e7e7e
        vertical_mask = 0x00ffffffffffff00
        allside_mask = 0x007e7e7e7e7e7e00

        op_horizontal_masked = opponent_bit & horizontal_mask
        op_vertical_masked = opponent_bit & vertical_mask
        op_allside_masked = opponent_bit & allside_mask
        return op_horizontal_masked, op_vertical_masked, op_allside_masked

    """
    合法手の取得（ビットボード）
    """
    def get_legal_moves_bitboard(self, player=None):
        if player is None:
            player = self.current_player
        
        me = self.black if player == BLACK else self.white
        opponent = self.white if player == BLACK else self.black
        empty = ~(me | opponent) & 0xFFFFFFFFFFFFFFFF

        op_h_masked, op_v_masked, op_all_masked = self.get_op_masked_bit(opponent)

        legal_moves = self.legal_l(me, op_all_masked, empty, 9)
        legal_moves |= self.legal_l(me, op_v_masked, empty, 8)
        legal_moves |= self.legal_l(me, op_all_masked, empty, 7)
        legal_moves |= self.legal_l(me, op_h_masked, empty, 1)
        legal_moves |= self.legal_r(me, op_h_masked, empty, 1)
        legal_moves |= self.legal_r(me, op_all_masked, empty, 7)
        legal_moves |= self.legal_r(me, op_v_masked, empty, 8)
        legal_moves |= self.legal_r(me, op_all_masked, empty, 9)

        return legal_moves

    """
    合法手の取得
    """
    def get_legal_moves(self, player=None):
        moves = []
        moves_bit = self.get_legal_moves_bitboard(player)
        while moves_bit:
            lsb = moves_bit & -moves_bit
            pos = lsb.bit_length() - 1
            moves.append(pos)
            moves_bit ^= lsb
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
