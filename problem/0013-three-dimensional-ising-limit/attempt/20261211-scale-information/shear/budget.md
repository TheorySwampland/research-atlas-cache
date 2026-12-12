# 对达到压强的实际两层改权保留单层熵预算

ising-04，Lacia。用 [首项稿](limit.md) 的场、单位和固定 $d_0$。本页只取真实原格磁切线，不在辅助双层先取局部唯一性。采用 [均场二次项][well]、[剖面稿][profile]、[全频上盖][grid]、[两次积分 (2)–(4)][envelope] 的候选链。按 $Z=X,Y$ 置
$$
  k_Z=F_Z(1)-1/2,\qquad
  Q_Z(l)=l^{-3}g_Z(1/l)^2\quad(l\ge1).
$$
记 $\mu_Z$ 为零场大域先验，对数矩母函数为 $\Lambda_Z$。

## 真实的有限维改权

物理盒 $B$ 是边长趋无穷的立方，$B_X=B,B_Y=DB$。$B_Z^+$ 是在原生坐标将各面向外移一个足够大的**固定**距离所得长方体。该距离取十即可。以 $P_n$ 表 $B$ 的细分小立方平均投影，离开 $B$ 取零，网格趋细。第二层取同一物理分片，$Y_D(x)=Y(Dx)$。对充分大 $T$ 固定
$$
              \lambda=1-\epsilon_T^2\in(0,1)
$$
并令 $\mathbb Q$ 相对独立先验的密度正比于
$$
                    \exp\{\lambda\langle P_n X,P_n Y_D\rangle\}.
$$
每次先令 $n\to\infty$，再令 $B$ 穷尽，最后 $T\to\infty$。下文以内外极限的上极限表示上盖，下极限表示下盖。用 [双层积分][integral]及[压强的形状换元][shape]，前两个极限给 $\Pi_D(\lambda)$。亦可用下文 (4) 在稍大的固定 $\lambda'<1$ 取得固定域一致可积性。对 $1\le t\le2$，[原生比较][native] 给 $\Pi_D(t)$ 的共同有限上盖。由凸性、非负性，
$$
         |\Pi_D(1)-\Pi_D(\lambda)|\le C\epsilon_T^2,\qquad
                           \Pi_D(\lambda)\ge M-C\epsilon_T^2 .       \tag{1}
$$
第二条只需均场下盖，亦可用[本批下盖](lower.md)。不要求在剂量一附近有一致高阶导数。

给定另一层，$Z$ 在 $\mathbb Q$ 下是按实二次窗 $w_Z$ 改权的单层 $P=\mu_{Z,w_Z}$，记 $m$ 为其在 $B_Z^+$ 的均值密度。此时 $w_X=\lambda P_nY_D$，$w_Y=(\lambda P_n X)\circ D^{-1}$。固定另一层定义
$$
       S_Z=H(P\mid\mu_Z)-\tfrac12\int_{B_Z^+}m^2+k_Z|B_Z^+|.
$$
$m$ 可由 [剖面稿][profile] 取得。把 $m$ 限在该长方体外面补零，以 $\mu_{Z,m}$ 表再按这份确定窗改权的先验。直接分解
$$
 \boxed{\begin{aligned}
    S_Z&=H(P\mid\mu_{Z,m})
              +k_Z|B_Z^+|+\tfrac12\|m\|_2^2-\Lambda_Z(m),\\
    S_Z&\ge H(P\mid\mu_{Z,m})\ge0,\\
    \int_{B_Z^+}(|m|-1)^2+
       \int_{B_Z^+}\int_{B_Z^+\cap\{|x-y|\le L\}}
                   |m(x)-m(y)|^2\,dy\,dx &\le C_L S_Z .
 \end{aligned}}                                                     \tag{2}
$$
后两条是[均场二次项 (2)、(3)][well]，任意固定 $L$。第一条的相对熵系数一在细盒中仍保留。

## 留下一份代价再积分

记 $m^\circ=\chi m$，用 [剖面稿][profile] 的确定光滑截止 $\chi$，覆盖全部 $B_Z$ 及固定余量。对任意 $0<\eta\le1$，取足够小的 $c_{Z,\eta}>0$，定义
$$
 G_{Z,\eta}(q)=\left(1+c_{Z,\eta}\min(|q|^2,1)
        + c_{Z,\eta}\mathbf1_{|q|\ge1}/Q_Z(|q|)\right)^{-1}.
$$
由[全频稿末段][grid]对真实最优改权的估计和[剖面 (1)][profile]的低频估计，
$$
      \frac12\int G_{Z,\eta}^{-1}|\widehat{m^\circ}|^2dq_*
        \le\tfrac12\|m\|_2^2+\eta S_Z+C_\eta|\partial B_Z^+|.
                                                                    \tag{3}
$$
这里 $dq_*=(2\pi)^{-3}d^3q$。故在
$\Lambda_Z(w_Z)=\langle w_Z,m^\circ\rangle-\|m\|_2^2/2-S_Z+k_Z|B_Z^+|$
中用 (3) 配方，得到
$$
     \Lambda_Z(w_Z)+(1-\eta)S_Z
        \le k_Z|B_Z^+|+C_\eta|\partial B_Z^+|
               +\tfrac12\int G_{Z,\eta}|\widehat w_Z|^2dq_* .
$$
以 $Z=X,\eta=1/2$ 开始，按第二层边际 $\mathbb Q_Y$ 积分并减 $H(\mathbb Q_Y\mid\mu_Y)$。左侧即联合对数配分加 $\frac12 E_{\mathbb Q} S_X$。右侧最后的二次项与减掉的熵由 Gibbs 变分换成第二层的二次指数积分。按[两次积分][envelope]以 $G_{Y,1}$ 作其上盖，得到前两重极限后
$$
 \begin{aligned}
    \Pi_D(\lambda)+\tfrac12\limsup_{B}\limsup_n
                           |B|^{-1}E_{\mathbb Q} S_X
       \le M+\tfrac12\int-\log(1-\lambda^2
                           G_{X,1/2}(q) G_{Y,1}(D^{-\mathsf T}q))\,dq_* .
 \end{aligned}                                                      \tag{4}
$$
先固定 $T$，面积误差消失。所用高斯线性化在有限维投影上，两个受限乘子的范数都不超过一，Hilbert–Schmidt 范数随投影收敛。固定 $\lambda<1$ 给迹级数的可和上盖，不用在 $\lambda=1$ 交换迹级数与极限。调换积分顺序可同样保留 $S_Y$。以下同一理由允许把 $G_{X,1/2}$ 换为任意固定的 $[0,1]$ 值偶二次可积乘子，须先取得相应的二次上盖。

由下节和 (1)，
$$
    \boxed{\quad
      \limsup_B\limsup_n |B|^{-1} E_{\mathbb Q}(S_X+S_Y)
                                  \le C\epsilon_T .
           \quad}                                                  \tag{5}
$$
由 (2)，两个条件相对熵 $H(P\mid\mu_Z)$ 的体积平均期望也一致有界。这后一结论仅为 $O(1)$。

## 对数积分的主频带

取任意固定 $\eta,\eta'>0$ 不超过一。以 $k=D^{-\mathsf T}q$ 换元，$q=(dT k_1,T k_2,k_3/(dT^2))$，$k_\perp=(k_1,k_2)$，Jacobi 系数为一。令
$$
       \mathcal L_T(q)=-\log(1-G_{X,\eta}(q)G_{Y,\eta'}(k)).
$$
则
$$
 \boxed{\quad \int\mathcal L_T(q)dq_*=O(\epsilon_T),\qquad
       \lim_{A\to\infty}\limsup_{T\to\infty}
         \epsilon_T^{-1}\int_{k\notin E_A}\mathcal L_T(q)dq_*=0 ,
       \quad E_A=\{A^{-1}\le |k_\perp|\le A,\ |k_3|\le A\}.
     \quad}                                                        \tag{6}
$$
在 $|q|<1$，取 $(q_1,q_2,k_3)$ 作变量，费用 $1/(dT^2)$。$|k_3|\le1$ 时对数奇点以三个变量的欧氏模处理，$|k_3|>1$ 时有可积的 $C(1+|k_3|)^{2\beta-3}$ 上盖。这份 $O(T^{-2})$ 是 $o(\epsilon_T)$，因 $2\alpha>1$。对 $|q|\ge1$，对数至多为乘积的固定倍。除以 $\epsilon_T=Q_X(T)$ 后由滑动幂上盖为
$$
      C\left(|k_\perp|^{2\alpha-3}
                      +|k_\perp|^{2\beta-3}\right)(1+|k|)^{2\beta-3}.
$$
先积 $k_3$，横平面近零需要 $2\alpha>1$，无穷远需要 $4\beta<3$。这给 (6)，且两层互换 $\eta,\eta'$ 不改变论证。

[well]: ../band/well.md
[profile]: ../band/penalty.md
[grid]: ../band/grid.md
[envelope]: ../band/envelope.md
[shape]: ../band/shape.md
[integral]: ../relative/continuity.md
[native]: ../band/native.md
