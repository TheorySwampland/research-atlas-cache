# 有号钉值的一批同向改变

取[入口](README.md)的原格，在有限集 $S$ 上给出自旋图样 $s$。写
$$
       L(s)=\lim_{|y|\to\infty}
                \frac{E[\sigma_y\mid\sigma_S=s]}{G(0,y)},
       \qquad C(A)=\lim_{|y|\to\infty}
                \frac{E[\sigma_y\mid\sigma_A\equiv+1]}{G(0,y)}
                    \quad(A\subset S).
$$
这些量由[远端投影](../../higher/signed.md)存在，$C(\varnothing)=0$。对 $A\subset\{i:s_i=-1\}$，以 $s^A$ 表只把 $A$ 翻正。采用[三次容量 (1)](../capacity.md)、09 端[首根上盖 (1)–(2)](../../../20261211-ising-c4-09/radius.md)、01 端[任意实背景小增量 (1)](../../../20261211-c4-01-dilation-order/covariance/increment.md)及所引的有限图候选输入。

## 单站增量能同时下盖整组

无须 $S$ 稀疏。给定固定 $\zeta>0$，
$$
 \boxed{\quad
       \min_{i\in A}(L(s^{\{i\}})-L(s))\ge\zeta
        \quad\Longrightarrow\quad
        c_\zeta C(A)\le L(s^A)-L(s)\le2 C(A).
 \quad}                                                            \tag{1}
$$
上盖对任意一份背景成立。两份原格图样只在 $A$ 不同时，净磁荷差的绝对值也至多 $2C(A)$。确实，在 $A$ 之外保留共同钉值，先以全正、全负夹住，再用[实场差比较](../../box/posterior.md)撤掉共同背景。特别每站改变的代价至多二。

## 从容量取首根倒数有界的权

取 $A$ 上权 $0\le w\le1$，使
$$
             |w|=\sum_i w_i\ge c C(A),\qquad
   \sup_{0\ne u\le w}
      \frac{\sum_{i,j,l}u_i u_j u_l q_{1\vee\operatorname{diam}_\infty(i,j,l)}}
           {|u|}\le2 .                                             \tag{2}
$$
先由[三次容量](../capacity.md)取总能量不超过总权的近最优权，删去其中三次能量固定首站后余下两权之和大于二的点。质量至少留一半，每个子权仍满足 (2)。若只需对某个 $A'\subset A$ 翻号，且 $0\le w'\le w\mathbf1_{A'}$，下文将直接得到
$$
                     L(s^{A'})-L(s)\ge c_\zeta |w'|.               \tag{3}
$$
因此不必对每个子集另选权。

## 把硬翻改写成有限实场平移

删去全部已给站 $S$。在余图的每个站 $z$ 取实场
$$
         h_z=\beta_c\!\!\sum_{j\in S:j\sim z}s_j,\qquad
         v^{(i)}_z=2\beta_c\mathbf1_{\{z\sim i\}},
         \qquad v=\sum_{i\in A'}w'_i v^{(i)} .
$$
于是每一次硬翻恰好是沿 $v^{(i)}$ 平移一单位。所有操作先在足够大的自由宿主做。以 $m_y(h)$ 表删图实场磁化。对任意 $i$，
$$
   D m_y(h)[v^{(i)}]\ \ge\
          c\big(m_y(h+v^{(i)})-m_y(h)\big).                         \tag{4}
$$
确实，沿 $v^{(i)}$ 移动时任一截断二点乘配分平方是非负测度的 Laplace 变换。用[实场半凸性 (3) 的证明](../../box/positive.md)中的两份自旋，固定分歧集合及一致域的颜色，分歧域零场，二点读数非负。平移引入的指数只读一致域。平移量在 $[0,1]$ 时，这一 Laplace 变换以及配分平方各自的比值至多为 $e^{2|v^{(i)}|}$，$|v^{(i)}|\le12\beta_c$。积分即得 (4)，含协方差为零的情形。

## 在整个实背景上控制二阶余量

在删图零场中 $v$ 的首根倒数 $F(v)\le C_0$，常数只依模型。事实上 $v$ 只把 $w'$ 搬到邻站，每站送出质量至多为固定倍。若 $0\le u\le v$，在每个受点按各出发站送来的比例分摊 $u$，再按出发站汇总得到 $\tilde u\le12\beta_c w'$，总权不变。三标直径截在一后只改固定倍，故 (2) 使 $u$ 的能量至多为 $C|u|$。零场删图二点由完整格上盖，09 端首根界适用于每个有限宿主。

取固定小数 $\theta>0$ 使 $F(\theta v)\le1/8$。在 01 端小增量稿的公式中置 $f=\theta v$，$a=b=\epsilon\mathbf1_y$，$\epsilon\downarrow0$。所需磁化恰为 $\tanh\epsilon\sum_z\theta v_z G_{\rm del}(y,z)$，小于 $1/8$ 对充分小的 $\epsilon$ 成立。对该稿的 $\log(M_{h+a}(z)/M_h(z))$ 除以 $\epsilon$，在固定有限图上取极限，得到
$$
 \left|m_y(h+\mathrm i z\theta v)-m_y(h)\right|
        \le C|z|\theta\sum_jv_j G(y,j)
                     \quad(|z|\le2).
$$
这里右侧用了完整图二点上盖；有限图的解析分支和无零性由所引稿保证。故在实方向 $0\le t\le1/2$ 有
$$
  m_y(h+t\theta v)-m_y(h)
       \ \ge\ t\theta D m_y(h)[v]
                     -C t^2\theta\sum_jv_jG(y,j) .                 \tag{5}
$$
用半径一的 Cauchy 系数估计即可。常数不随 $S,A',s$ 变化。尤其无需假设 $h$ 或 $h+v$ 同号。

## 极限次序

因 $w'\le1$，可令 $\theta\le1$，(5) 左侧至多为全部 $A'$ 硬翻后的差。右侧线性项用 (4) 降为各单翻的正组合，故只需传递真图样条件均值。先自由耗尽，再除以 $G(0,y)$ 把 $y$ 送远，且 $|v|\le12\beta_c|w'|$，得
$$
                  L(s^{A'})-L(s)
                     \ge \theta t(c\zeta-C't)|w'| .
$$
固定 $t$ 充分小得 (3)，再取 $A'=A,w'=w$ 得 (1)。
