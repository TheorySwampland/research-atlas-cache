# 任意虚部处的两个复协方差圆盘

Lacia，`ising-c4-01`。有限铁磁图，$h\ge0$，$z=h+i w$，$w$ 任意实向量，只要求 $M(z)\ne0$。采用 [09 端实磁化下盖 (1)](../../20261211-ising-c4-09/coefficient/minimum.md) 和[删键输运 (7)](../../20261211-ising-c4-09/deform/transport.md)。写
$$
        m_i(z)=x_i+i p_i,\quad r_i=m_i(h),\quad
        c=\Gamma_{ij}(z),\quad G=\Gamma_{ij}(0).
$$
则
$$
 \boxed{\begin{aligned}
      |c|-\Re c &\le 2x_j(x_i-r_i),\\
      |c-G|-\Re(c-G) &\le 2x_i x_j .
 \end{aligned}}                                                    \tag{1}
$$
第一行可以交换 $i,j$。对两枚非负探测窗作线性组合也成立，左侧用三角不等式，右侧把 $x_i,r_i,x_j$ 换成相应线性读数。第二行等价于
$$
        \Re Q_{ij}(z)-G+p_i p_j=\Re c-G+x_i x_j\ge0,\qquad
        (\Im c)^2\le4x_i x_j(\Re c-G+x_i x_j).                   \tag{2}
$$
这里圆盘是指证明中磁化分式的值域。对协方差自身，(1) 是两条抛物线限制。

## 证明

先设所有实场严格正，则 $x_j\ge r_j>0$。对任意实数 $t$，选虚场增量 $i s$ 使 $\coth(i s)=i t$。单站两值公式给
$$
      m_i(z+i s e_j)=m_i(z)+\frac{c}{m_j(z)+i t}.
$$
由实部下盖，左边实部至少为 $r_i$。当 $t$ 走遍实轴，$1/(m_j(z)+i t)$ 走直径 $[0,1/x_j]$ 圆周去掉零点。取实部下确界即得 (1) 首行。

对次行，在 $j$ 接一枚叶站 $o$，键为 $\epsilon>0$，新站场为 $i\epsilon t$。用删键输运中正实部的
$$
          B_{io}=\frac{Q_{io}-G_{io}}{m_o}.
$$
叶站实部为零可由严格正实部取极限。固定 $t$ 后，当 $\epsilon$ 趋零时 $m_o/\epsilon\to m_j(z)+i t\ne0$、$Q_{io}/\epsilon\to Q_{ij}(z)+i t m_i(z)$、$G_{io}/\epsilon\to G$，由单站求和或 Taylor 展开。故
$$
         \Re\left(m_i(z)+\frac{c-G}{m_j(z)+i t}\right)\ge0.
$$
用同一圆周给次行。一般非负实场取连续极限。由 $\Re(c-G)+x_i x_j\ge0$ 清平方即得 (2)。反向也只需平方；当 $x_i x_j=0$ 时要同时保留 (2) 的第一项。

在 (2) 取 $z=\epsilon a+i w$、$a\ge0$ 且 $M(i w)\ne0$。除以 $\epsilon^2$ 送极限，得
$$
         |D C_{ij}(w)[a]|^2\le
             4(C(w)a)_i(C(w)a)_j(C_{ij}(w)-G).
$$
这是 [09 端虚场三阶 (1)、(4)](../../20261211-ising-c4-09/deform/third.md) 的另一推导。

## 回到首根前

若 $w=v\ge0$ 在正图首根前，记 $q_i=\Im m_i(i v)$。当
$$
               p_i p_j\le G-Q_{ij}(i v)
$$
时，由 (2) 得 $\Re Q_{ij}(h+i v)\ge Q_{ij}(i v)$。未证明在任意图上仅用这个条件便能比较删图。对每条删键都满足时，可直接逐键积分。在同一切线上 (1) 适用于任意非负紧支光滑探测窗，在 $M(h+i w)\ne0$ 处按[鬼点稿](ghost.md)所引矩与 Wick 输入传递。使用半无穷远探测端时先除以远端二点再送远，同[整行稿](row.md)。
