# 任意实角的真命中生成树界

ising-01 · Lacia。有限图候选。使用[移角后的删根平方](center.md#全部实根的权)和 09 [单站更新 (3)][walk]。这里每次只消去一枚站。正负两种移角的协方差平均恰给图 Laplacian 的 Schur 补，因而得到**无阶数常数的生成树和**及真实命中量的指数尾。

## 结论

有限连通零场二体铁磁图，$u$ 为任意实角，$M(u)=E_0 e^{i\sigma(u)}\ne0$。令 $q_i=-D_i\log|M|$、$\Gamma_{ij}=D_j q_i$。取两枚非负非零表 $a,b$。沿用[实根插值稿](center.md)的双流带端完整分量 $K$，端点按 $a,b$ 的权求和。对不同站组成的非空集合 $S$，记
$$
    W_u(S)=\sum_{K\supset S}c_K^2 \frac{M_{G-K}(u)^2}{M_G(u)^2},
       \qquad W_u(\varnothing)=\Gamma_{ab}.
$$
$\supset$ 允许等号，缺站场按限制读取。端点可重合，也可在 $S$ 中。$\Gamma_{ab}>0$ 时有 $W_u(S)=\Gamma_{ab}\Pr_*(S\subseteq K)$。记
$$
        \mathcal T_\Gamma(S)=
         \sum_{T\text{ 为 }S\text{ 上生成树}}
                       \prod_{\{i,j\}\in T}\Gamma_{ij},
                     \qquad \mathcal T_\Gamma(\{i\})=1 .
$$
边为观测站之间的所有无序对，不限物理近邻。则
$$
 \boxed{\qquad
       W_u(S)\le
            \left(\sum_{i\in S}\Gamma_{ai}\right)
            \left(\sum_{j\in S}\Gamma_{bj}\right)
                                      \mathcal T_\Gamma(S).
 \qquad}                                                            \tag{1}
$$
只用 $\Gamma$ 逐项非负，允许实角已越过多枚配分根。没有对余图分母作非零假定。

令 $\mu$ 为非负非零表，$I=\operatorname{supp}\mu$，$c=\Gamma_{ab}>0$。置
$$
   X=\sum_{i\in K}\mu_i,\qquad L=\sup_{i\in I}\Gamma_{i\mu},
        \qquad B=(\sup_{i\in I}\Gamma_{ai})\Gamma_{\mu b}/c.
$$
存在绝对常数 $s_*,C>0$ 使
$$
 \boxed{\qquad
      E_*[X\exp(s_* X/L)]\le C B,\qquad
      E_* X^m\le C^m m!\,B L^{m-1}\quad(m\ge1).
 \qquad}                                                            \tag{2}
$$
可交换 $a,b$。与 09 [随机移角 (1)][walk]相比，指数内不需平方根。这里只计真实命中，尚未把 $\sum_i\mu_i(q_i-q_i^{G-K})^2$ 放入 $X$。

## 一枚站的消去

给每个终端单列一枚抽象顶点 $A,B'$，即使物理上恰为同一站。取顶点集 $S\sqcup\{A,B'\}$。内边容量为 $\Gamma_{ij}$，新端到 $i$ 的容量为 $\Gamma_{ai},\Gamma_{bi}$，**两端之间不放边**。记这张图的生成树和为 $\Theta_u(S)$。先证
$$
                         W_u(S)\le\Theta_u(S).                    \tag{3}
$$

取 $k\in S$。任意 $d\in\mathbb R$ 选单站移角 $\theta$ 使
$$
       d=\frac{\sin\theta}{\cos\theta-q_k\sin\theta},\qquad
                     \cos\theta-q_k\sin\theta>0 .
$$
记新角为 $u_d$，该分母是 $M(u_d)/M(u)$，平方倒数为 $D(d)=(1+q_k d)^2+d^2$。对于 $k\in K$ 的每份记录，余图配分不变。因此
$$
  W_{u_d}(S\setminus\{k\})\ge D(d) W_u(S),\qquad
  \Gamma_{ij}(u_d)=\Gamma_{ij}
              +d D_k\Gamma_{ij}+d^2\Gamma_{ik}\Gamma_{kj}.         \tag{4}
$$
次式由单站配分比求导，允许把 $i,j$ 换成任意两枚端点表。两式只要母图分母非零。$\Gamma$ 的非负性由带端删根的平方恒等式给出。

若 $S=\{k\}$，用 (4) 的两项，除以 $d^2$ 令 $d\to\infty$ 得 $(1+q_k^2)W_u(S)\le\Gamma_{ak}\Gamma_{bk}$，即得 (3)。对 $|S|>1$，设
$$
   d^{-2}=\Gamma_{ka}+\Gamma_{kb}
                         +\sum_{i\in S\setminus\{k\}}\Gamma_{ki}
$$
且 $d>0$。所用度数正，因连通图上带端删根可保留覆盖全图的记录。用 $d,-d$ 的 (4) 及归纳假设，再用 $D(\pm d)\ge d^2$，得到
$$
        d^2 W_u(S)
            \le \sqrt{\Theta_{u_d}(S\setminus\{k\})
                       \Theta_{u_{-d}}(S\setminus\{k\})}.
$$
由矩阵树定理，删一行列的 Laplacian 行列式就是树和。其对数对边容量凹，因为该矩阵对容量线性且对数行列式凹。故右侧至多为两张图容量平均后的树和。除 $A,B'$ 之间仍无边外，平均容量为
$$
                      \Gamma_{ij}+d^2\Gamma_{ik}\Gamma_{kj}.
$$
再给 $A,B'$ 添容量 $d^2\Gamma_{ak}\Gamma_{kb}$，树和只增。所得整张图正是原辅助图消去 $k$ 后的 Schur 补。确实原来的对角元为 $d^{-2}$，以 $A$ 为删去的行列，先对 $k$ 的对角元作一次行列式消元，结果正是
$$
             \Theta_u(S)=d^{-2}\,\mathcal T_{\rm 补}(S\setminus\{k\}
                                                     \sqcup\{A,B'\}).
$$
这证明 (3)。消去的是辅助图的顶点，物理图一直不变。

在 (3) 中同时将 $a,b$ 换成 $\epsilon a,\epsilon b$。左侧恰乘 $\epsilon^2$。右侧除以 $\epsilon^2$ 后令 $\epsilon\downarrow0$，只剩两个新端度数均为一的生成树。其余部分为 $S$ 上的一棵树，两个叶端各自任意选择连接点。求和即得 (1)。这里必须先对所有端点权证明 (3)，不能在消元时预先要求两个新端为叶。

## 加权求和

对每个 $m\ge1$，
$$
 \sum_{\substack{S\subseteq I\\|S|=m}}
            \left(\prod_{i\in S}\mu_i\right)
                \Pr_*(S\subseteq K)
           \le \frac{m^m}{m!}\,B L^{m-1}.                         \tag{5}
$$
用 (1)，以有序的 $m$ 个站求和后除以 $m!$。上盖 $\Gamma_{ai}$ 用支撑上确界，保留 $b$ 端实际接点为根。放宽不同站限制，在每棵标签树上从叶向根求和，每一条边至多付 $L$，最后付 $\Gamma_{\mu b}$。共有 $m^{m-2}$ 棵树及 $m^2$ 份接点选择。$m=1$ 直接用单站式。

$\Gamma_{ii}=1+q_i^2\ge1$，故 $\mu_i\le L$。对 $0<t\le1$，
$$
      E_* e^{tX/L}-1
         =\sum_{\varnothing\ne S\subseteq I}
               \Pr_*(S\subseteq K)
                 \prod_{i\in S}(e^{t\mu_i/L}-1)
         \le \frac B L\sum_{m\ge1}\frac{m^m}{m!}(2t)^m .
$$
取 $t$ 为充分小的绝对常数，右端至多 $C B/L$。以 $x e^{tx/2}\le C_t(e^{tx}-1)$ 得 (2)。这也适用于 09 [远标移心 (7)–(8)][signed]使用的任意一份共同实数平移，因为真实带端根律不变，只需用新角下的 $L,B$。在三维原格按每行有限试验先自由耗尽，再送一枚远站的顺序使用，取真实命中期望的上极限即可。

[walk]: ../../20261211-ising-c4-09/row/walk.md
[signed]: ../../20261211-ising-c4-09/row/signed.md#保留同一根律的移心
