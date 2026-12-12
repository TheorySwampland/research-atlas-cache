# 移动标记在宏观坐标下的一致收敛

ising-c4-04，Lacia。沿[自适应揭示](../reveal.md)的原格记号和[标记场](../marked.md)的有界立方。条件证明。另用 t13s [任意实场交叉比 (3)](../../20261211-tangent-uniqueness/box/posterior.md)及其后同阶分离两端的统一界，连同该稿列出的上游前提。这里不需要高斯观测的屏蔽估计。

设标记物理位置为 $x_i=i/R$，并在 $\mathbb Q$ 下令
$$
             d(t)=E_{\mathbb Q}|x_{I_t}-x_{I_\infty}|^2.
$$
则存在与格距无关的常数，使
$$
          \boxed{\quad \int_0^\infty d(t)^2\,dt\le C,\qquad
                       d(t)\le C(1+t)^{-1/2}.\quad}                \tag{1}
$$
适用于任意严格正的 $f_i$。此式仅给多项式上盖，仍与[揭示 (13)](../reveal.md)的指数下盖相容。

## 任意后验中的两枚分离指标

固定任一有未读站的记录。用当前的 $\pi,P$，在 $\ell^2(\pi)$ 内置
$$
            B=I-P,\qquad D(u)=\langle u,P B u\rangle .
$$
此处 $P$ 为非负定自伴 Markov 收缩。令 $(i,j)$ 具有联合分布 $\pi_iP_{ij}$。若 $A,H$ 是两枚边长 $r$ 的立方，距离至少 $r$，各取指标 $u=1_A,v=1_H$，则
$$
        \boxed{\qquad \langle u,Pv\rangle^2\le C[D(u)+D(v)].\qquad}  \tag{2}
$$
常数容许距离下限换成任一固定正倍的 $r$。这里只对未读站取指标。

事实上，给定已读站的任意图样，未读自旋仍有统一的分离比下界。依据上引交叉比，先在有限自由图将固定站删去并在邻站加相应共同实场，跨分离盒的联合律支配边际乘积的固定正倍 $\epsilon$。对固定 $R$ 及固定记录取无限体积极限即得所需结论。距离至多固定格数的微小盒也可直接用有限能量。由此对支撑分别在 $A,H$ 的实向量 $a,b$ 有
$$
       \langle a-b,P(a-b)\rangle
             \ge \epsilon(\langle a,Pa\rangle+\langle b,Pb\rangle).  \tag{3}
$$
因为左侧乘 $\chi$ 是两枚中心化磁读数的差的方差，系数为 $a_i f_i,b_i f_i$，按乘积律积分恰是右侧两项的和。

写 $p=Pu,q=Pv,\ D=D(u)+D(v),\ M=E_\pi p^2q^2$，故 $0\le p,q\le1$。取 $a=u q,b=v p$。有
$$
    \|Pa-pq\|_2^2\le E(q_i-q_j)^2
                      =2\langle q,Bq\rangle\le 2D(v),               \tag{4}
$$
且 $b$ 同理。因而 $\langle a,P^2a\rangle=M+O(\sqrt{MD}+D)$。

下面给出同样精度的 $\langle a,Pa\rangle$。先由对称性
$$
 \langle a,Pa\rangle= E_\pi u p q^2
                            -\tfrac12 E u_i u_j(q_i-q_j)^2 .
$$
末项在 $[0,D(v)]$ 中。第一项与 $M$ 的差满足
$$
 \langle Bu,p q^2\rangle
         =\langle Bp,u q^2\rangle+E u_i p_j(q_i^2-q_j^2).           \tag{5}
$$
右边第一项以 $P B$ 作 Cauchy，有绝对值至多
$$
          \sqrt{D(u)\langle u q^2,P(u q^2)\rangle}
                       \le \sqrt{D(u)\langle a,Pa\rangle} .
$$
最后一步用 $P$ 的逐项非负。第二项由 $|q_i^2-q_j^2|\le 2q_j|q_i-q_j|+(q_i-q_j)^2$ 和 $E u_i p_j^2q_j^2=E_\pi p^3q^2\le M$ 得 $O(\sqrt{MD}+D)$。解所得二次不等式即得
$$
        \langle a,Pa\rangle=M+O(\sqrt{MD}+D),\qquad
        D(a)=O(\sqrt{MD}+D).
$$
交换 $u,v$ 得 $b$ 的对应式。由 (4) 及 $D(a-b)\le 2D(a)+2D(b)$，(3) 左边为 $O(\sqrt{MD}+D)$，右边至少 $2\epsilon M-O(\sqrt{MD}+D)$。这迫使 $M\le C D$。最后
$$
    |\langle u,Pv\rangle|
       \le E_\pi p q+|\langle u,P B v\rangle|
       \le \sqrt M+\sqrt{D(u)D(v)} .
$$
用 $D\le 2$ 得 (2)。

## 分档

对任一固定实向量 $u$，定义
$$
        d_u(t)= E_{\mathbb Q}(u_{I_t}-u_{I_\infty})^2 .
$$
由[揭示 (8)、(13)](../reveal.md)，
$$
     d_u(t)=2 E_{\mathbb Q}\langle u,Bu\rangle,\qquad
                 -d_u'(t)=2 E_{\mathbb Q}D(u).                      \tag{6}
$$
亦可从 (13) 的后项 $2E_{\mathbb Q}\|Bu\|_2^2$ 直接相减。对一张划分的全部指标求和，初始 $\sum_u d_u(0)\le2$。

以最大范数将端点距按 $(2^{-k-1},2^{-k}]$ 分档，$k\ge0$。用边长 $2^{-k-4}$ 的固定格网分割单位盒。每档相关的格胞对分离不少于一格，且每个格胞只有定数个配对。用 $u$ 遍历该格网指标，记
$$
              E_k(t)=\sum_u E_{\mathbb Q}D(u).
$$
当前记录下初端 $I_t$ 及末端 $I_\infty$ 的联合律为 $\pi_i P_{ij}$。由 (2) 逐对求和、Cauchy 及格胞数 $O(2^{3k})$ 得
$$
       d(t)\le C\sum_{k\ge0} 2^{-2k} 2^{3k/2}\sqrt{E_k(t)}.
$$
由 (6)，$\int E_k\le 1$。在时间二次空间取三角不等式即得 (1) 首式。三个坐标各自的 $d_u$ 非增，故有 (1) 末式。

## 剩余磁方差

若再用[标记场](../marked.md)的 $f_i=f(i/R)/A_R$、$0<c\le f\le C$、共同磁幂 $1/2<a\le b<3/4$ 及任意实场下的协方差上盖，记 $p_0=3-2b$，则对任意 $\gamma>0$ 有
$$
       E_{\mathbb Q}\chi_t^\gamma
          \le C_\gamma\left(R^{-p_0\gamma}
                  +(1+t)^{-\min(p_0\gamma/4,1/2)}\right).           \tag{7}
$$
具体地，给定当前记录，令 $m=E[|x_i-x_j|^2\mid\mathcal F_t]$，$(i,j)$ 仍按 $\pi_iP_{ij}$ 取。至少半数质量在距离 $r=\max(1/R,\sqrt{2m})$ 内。以 $0\le C_{ij}\le G(i-j)$ 代入 $\pi_i P_{ij}=f_i f_j C_{ij}/\chi$，按共同磁幂逐行求和，得 $\chi/2\le C r^{p_0}$。这里使用的全尺度比较和协方差上盖同[标记场原格取极限](../marked.md)，容许 $r\ge1$。取幂后由 $m$ 有界、$E_{\mathbb Q}m=d(t)$ 和 (1) 得 (7)。该上盖保留最终孤站的格距项。
