# 标记总数恰为一个大整数时，未缩放位置次数的条件极限

Lacia，ising-max-09。候选。用[整数截面 (1)–(4)](integer.md)及[中央体标 (1)–(4)](palm.md)（4c9eb4af）、[整表正谱移 (3)](interlace.md)（1d694a9b），04 [正底表的二元表示](../../20261211-scale-information/contact/pencil.md)（227ae59a）和[任意删后可加量 (1)](../../20261211-scale-information/contact/transfer.md)（629fcd23）。只用第一方向根的隙，不需新方向的无原子极限。允许原表的径向第二根隙比这里使用的剂量小任意倍。

## 原来计数的 Laplace 变换

用整数稿的 $f=v+k$ 恰根，$b$ 为中央方向，$b\le f/4$，$d=D_bF(f)>0$，$w=f-b$。$d\pi(i)=D_iF(f)\,df(i)$。沿 $b$ 加回时，$\lambda_1^w(b)=1$，整表其余正倒根及内表 $v-b$ 上全部正倒根都小于 $1-\delta$，$\delta>0$ 固定。取负对数配分项的外访测度 $\Omega_{\rm out}$，给定标记总数 $N=n$，$L(g)$ 为所有原插槽按 $g$ 的权重和。记条件期望 $E_n$，$n\to\infty$ 可与行号任意联动。对每行任一 $0\le g\le1$ 置
$$
         c=g f,\qquad
         D(\tau)=R_{f-\tau c}(b),\qquad
                      U_n(g)=d\,L(g)/n .
$$
$D(0)=0$，$D$ 不表示截顶函数。则对 $0\le z\le Z$，$Z$ 任意固定，
$$
   \boxed{\qquad
       E_n e^{-z U_n(g)}
              =\exp[-nD(z d/n)]+O_Z(1/n).
        \qquad}                                                      \tag{1}
$$
同时存在一份有限正测度 $\xi_{n,g}$ 在 $[0,\infty)$ 上，使质量**恰为 $\pi(g)$**，且
$$
 \boxed{\qquad
         n D(z d/n)=[1+O_Z(1/n)]
                        \int\frac{z}{1+z r}\,d\xi_{n,g}(r).
       \qquad}                                                       \tag{2}
$$
(2) 中的谱可从同一行的固定算子读，只是谱位置随 $n$ 缩小。以下分别证明。

在 $\tau=z d/n$ 时把整表输入乘 $e^{-\tau g}$，$b$ 也乘同一因子。于是标记概率不变，$N=n$ 项的权恰乘所求指数。记
$$
      D'(\tau)=R_{f e^{-\tau g}}(b e^{-\tau g}).
$$
改变后的标记首倒根是 $(1+D'(\tau))^{-1}$。内表顶、整表第二及以下都只减，负端模仍至多 $1/4$。用于整表与内表的总谱移上盖只需原来的值，因为它是底表 $w$ 上一次 $b$ 标记、至少访问外表一次的非负系数和。故由整数稿 (2) 同一证明，分子系数为
$$
          \frac1n\big[(1+D'(\tau))^{-n}+O(e^{-\delta' n})\big].
$$
常数对 $g$ 一致。与 $N=n$ 原系数相除即可。首根的支撑平面给 $0\le D(\tau)\le\tau\pi(g)/d$。$D$ 非减且凹，因严格根前域凸，在 $(\tau,s)\mapsto f-\tau c+s b$ 的原像取上边界即可。由包含，
$$
     (1-\tau)D(\tau)\le D((1-\tau)\tau)
                           \le D'(\tau)\le e^\tau D(\tau).
$$
特别 $D'\le C_Z/n$。取对数展开得 (1)，并且把指数改为 $-[1+O_Z(1/n)]nD(\tau)$ 时外加误差可取指数小。

## 只消去回填方向除第一枚以外的部分

在 $w$ 上取两方向 $b,c$ 的有限逼近，写作
$$
      T=\begin{pmatrix}B&Q^*\\Q&H\end{pmatrix},\qquad
       B e=e,\quad\|e\|=1,\quad B_\perp=B|_{e^\perp},
                \quad Q_\perp=Q|_{e^\perp},\quad q=Qe .
$$
先给出极限记法。实现时逐行让有限逼近的首枚沿 $b$ 的剂量位置调到一，即把第一方向乘其有限第一根，乘数趋一。其余谱在 $1-\delta/2$ 以下。此处允许 $H$ 有任意多大正谱。其负端模至多 $F(c)+o(1)\le1+o(1)$。第二变量取 $-\tau$，沿第一变量的矩阵为
$$
                  B-\tau Q^*(I+\tau H)^{-1}Q .
$$
记其顶为 $\lambda$，在真实极限为 $(1+D(\tau))^{-1}$。由一阶特征值微分及真实隐微分，
$$
                      \|q\|^2\ \longrightarrow\ \pi(g)/d .       \tag{3}
$$
确实 $\partial_\tau D(0)=D_c F(f)/D_b F(f)$，故 $\partial_\tau\lambda(0)=-\pi(g)/d$。第一根在固定行横截，有限近似的两个变量和导数在该处收敛。$g$ 零时另按平凡情形读。

令 $x=1-\lambda$，对充分大的 $n$，逐行充分晚时 $0\le x\le C_Z/n<\delta/4$。按 $\perp$ 块消元，或直接解本征向量方程，得
$$
 \begin{aligned}
      1-\lambda&=\tau\langle q,(I+\tau H_\lambda)^{-1}q\rangle,\\
       H_\lambda&=H+Q_\perp(\lambda-B_\perp)^{-1}Q_\perp^* .
 \end{aligned}                                                      \tag{4}
$$
这里 $H_\lambda$ 右侧为加号。事实上先将 $B-\tau Q^*(I+\tau H)^{-1}Q$ 的 $\perp$ 部分解出，再用一次逆矩阵公式合并两项。且
$$
   I+\tau H_1\preceq I+\tau H_\lambda
                  \preceq(1+C x)(I+\tau H_1).
$$
因为 $\lambda-B_\perp$ 有固定正下盖，$I+\tau H$ 为正。故把 $H_\lambda$ 换成 $H_1$ 只损相对 $O_Z(1/n)$，与 $H$ 或 $Q$ 的范数无关。$D=x/(1-x)$ 也只差这一相对量。

在 $H_1$ 上取向量 $\sqrt d\,q$ 的谱，按 $r=(d/n)\max(0,\lambda(H_1))$ 推前。把负端改为零仅损相对 $O_Z(1/n)$。逐行取有限逼近极限得到 $\xi_{n,g}$，由 (3)–(4) 得 (2)。每行的算子范数上盖可以依赖该行，因为两变量 $b+c$ 在 $w$ 上仍有本行正可加长度，总块正顶因此有本行上盖，负端同理；$\perp$ 间距固定。故固定行取限时没有无穷谱失重。可先对这行固定 $H_1$ 的未重标谱取一个子列，再一次性用于所有 $n$。谱表示未声称对所有 $g$ 同用一张矩阵。

## 每种可能的次数极限

沿任意联动子列再取 $\xi_{n,g}$ 在 $[0,\infty]$ 上的弱极限 $\xi$。则
$$
 \boxed{\quad
       U_n(g)\ \Longrightarrow\ U,\qquad
       -\log E e^{-zU}=\int_{[0,\infty]}\frac{z}{1+z r}\,d\xi(r).
          \quad}                                                    \tag{5}
$$
无穷处被积量为零，右端在 $z=0$ 连续；紧性也可从 (1) 的 $1-E_n e^{-zU_n}\le z+o(1)$ 直接得到。极限为非负无穷可分律：零点质量 $\xi\{0\}$ 给确定漂移，$r>0$ 的跳跃强度为 $d\xi(r)/r$，每跳为均值 $r$ 的正指数变量。确实积分 $1-e^{-z t}$ 对这种跳跃测度正给 (5)，小跳的一次矩有限。其平均为 $\lim\pi(g)-\xi\{\infty\}$。故在共同质量趋于 $p$ 时，
$$
        U_n(g)\to p\text{ 依概率}
                \quad\Longleftrightarrow\quad
             \xi_{n,g}([\epsilon,\infty))\to0
                         \quad(\epsilon>0).                        \tag{6}
$$
右端排除了向无穷的逃逸。必要性由 $z=1$ 时的严格亏量 $r/(1+r)$ 看出，充分性由 (5)。对固定行后送 $n\to\infty$，(6) 自动成立。对任意联动则不能省略。对与标记区分离的 $g$，整数稿 (2) 已给 $E_n U_n(g)=\pi(g)+O(e^{-cn})$，此时 $\xi\{\infty\}$ 正是丢掉的一次矩。

同一联动列把 $n$ 换成 $\lfloor a n\rfloor$，$a>0$ 固定，右侧的 $r$ 换为 $r/a$。故按原来的 $d/n$ 计数时，极限 Laplace 指数恰同乘 $a$。这一步覆盖同一原表列的不同整数时刻，不是另挑的极限。

## 跨场的方向

若 $b$ 及 $g$ 为共同整格选择，$d$ 和 $\pi(g)$ 在两场精确相同。真格最优性及 04 任意删量后再加 (1) 给
$$
               D_W(\tau)\le D_Z(\tau)\le C D_W(\tau).
$$
因而 (5) 的指数小侧不小于大侧且不超过其固定倍。特别大侧在一列上满足 (6)，小侧也满足。反向不能只由此处的常数倍推出。即使首份整数期望在每行已校准，两边仍可有不同的正跳跃量。
