import matplotlib.pyplot as plt

class Tree:
    def __init__(self, root=None):
        self.root = root
        self.position_dictionary = {}
        self.x_counter = [0]


    def find_position(self, n, depth=0, h=1.8, v=1.6):
        if n is None:
                return None
        
        left_child = self.find_position(n.left, depth = depth+1, h=h, v=v)
        right_child = self.find_position(n.right, depth = depth+1, h=h, v=v)
        
        if (left_child is None) and (right_child is None):
            x = self.x_counter[0]
            self.x_counter[0] +=1

        elif right_child is None:
            x = left_child

        elif left_child is None:
            x = right_child

        else:
            x = (left_child + right_child) / 2.0

        self.position_dictionary[id(n)] = (x * h, -depth * v)
        return x
        

    def paint_n(self, n, ax):
        if n is None:
            return
        
        x, y = self.position_dictionary[id(n)]
        if n.is_leaf():
            label = "leaf:" + format(n.value, ".3f") + "\ncount: " + str(n.count) 
            fc = "#FFF3C4"
        else:
            label= "[" + str(n.attribute) + " < " + format(n.value, ".1f") + "]"
            fc = "#DDEBFF"

        ax.text(x, y, label, ha="center", va="center", fontsize=18, bbox=dict(boxstyle="round,pad=0.4", fc=fc, ec="#175AA6", lw=1.4), clip_on=False)
        self.paint_n(n.left, ax)
        self.paint_n(n.right, ax)

    def paint_lines(self, n, ax):
        if n is None:
            return
        xp, yp = self.position_dictionary[id(n)]
        for child in (n.left, n.right):
            if child is not None:
                xc, yc = self.position_dictionary[id(child)]
                ax.plot([xp, xc], [yp, yc], color="#175AA6", linewidth=2.0, clip_on=False)
                self.paint_lines(child, ax)

    def paint_tree(self, figsize=(12, 6)):
        if self.root is None:
            print("Empty!")
            return
        
        No_leaves = max(1, self.get_leavesNo(self.root))
        depth = max(1, self.get_depth(self.root))

        width = max(figsize[0], int(No_leaves * 1.6))
        length = max(figsize[1], int(depth * 1.6))

        _, ax = plt.subplots(figsize=(width, length))
        ax.axis("off")

        self.position_dictionary.clear()
        self.x_counter[0] = 0
        self.find_position(self.root)

        self.paint_lines(self.root, ax)
        self.paint_n(self.root, ax)

        xs = [p[0] for p in self.position_dictionary.values()]
        ys = [p[1] for p in self.position_dictionary.values()]
        ax.set_xlim(min(xs) - 1.5, max(xs) + 1.5)
        ax.set_ylim(min(ys) - 1.5, max(ys) + 1.5)
        plt.tight_layout()
        plt.show()

    def get_leavesNo(self, n):
        if n is None:
            return 0
        if (n.left is None) and (n.right is None):
            return 1
        return self.get_leavesNo(n.left) + self.get_leavesNo(n.right)

    def get_depth(self, n):
        if n is None:
            return 0
        return 1 + max(self.get_depth(n.left), self.get_depth(n.right))



