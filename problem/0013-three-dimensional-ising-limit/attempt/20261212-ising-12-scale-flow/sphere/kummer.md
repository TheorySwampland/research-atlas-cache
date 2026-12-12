# 由极点两侧的角零点构造五个静止自旋行

Lacia，ising-12。固定三维最近邻、精确临界、单位键、零场、无限自由态的任一实际磁切线 $X$。采用 02 [单磁输入 (1)](../../20261211-ising-c4-02-entropy/front/magnetic.md)、[角零点 (1)](../../20261211-ising-c4-02-entropy/front/angular.md#零点)、t16w [磁质量与余弦支撑 (1)–(2)](../../20261211-conformal-locality/light/scalar.md)、[转动支撑及截尾 (4)–(7)](../../20261211-conformal-locality/midpoint/direction.md#转动的支撑性质)、07 [质量余弦传播](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)及各自候选前提。下文压到五行的波有形如 $e^{-cT^\alpha}$ 的长度尾，未将它当成短长度锐截与有限自旋的交。没有把质量锐截视为保持真实长度。

## 输出

用 $q>0$ 表位置调制频率，$A_q=\mu(e^{iqx})$，$M$ 为输出质量，$m$ 为输入磁质量，$S$ 为有号静止自旋，$P_j=\mathbf1_{S=j}$，$\mathcal J=MS$，$\Lambda$ 为真实长度。$J$ 为磁嵌入，$h_X(q)^2=K_X(1/q)/q$。取 $R_z(m)=(m^2+z)^{-1}$，设
$$
       V_q(s)=A_q J[q^2 R_{q^2s^2}],\qquad \Re s>0 .
$$
角号采用所引 02 的约定，$P_jV_q(s)$ 在 $s=1-i\operatorname{sgn}(j)M/q$ 具有至少 $|j|-2$ 阶零点，$|j|\ge3$。这是因为 $\mathbf1_{|S|>0}J=0$，故用 $A_q$ 或 $A_q-1$ 在这些行相同。$\Lambda$ 与 $A_q$ 强交换。

给定 $0<\alpha<1$，取 $1<\sigma<1/\alpha$。有绝对小常数 $c_0>0$，取任意实偶、支在 $(-c_0,c_0)$ 的 $\sigma$ 阶 Gevrey 窗 $\chi$，且 $\chi$ 在零附近恒为一。对 $-2\le j\le2$，令 $p_j$ 是 $[-1,1]$ 上正比于 $(1+a)^{2+j}(1-a)^{2-j}$ 的概率密度。存在真实内部波
$$
 \boxed{\quad
    W_q=\chi(M/q)\sum_{j=-2}^{2}P_j
                \int_{-1}^{1} p_j(a) V_q(1-i Ma/q)\,da .
             \quad}                                                 \tag{1}
$$
右边按输出谱对全纯向量作对角代入。具体可在 $s=1$ 展开，由 $c_0<1/8$ 和共同内紧界保证二次范数收敛。则
$$
 \boxed{\begin{aligned}
      &\|W_q\|\le C h_X(q),\qquad
        \|\mathbf1_{\Lambda>T/q} W_q\|\le
                      C e^{-c T^\alpha}h_X(q)\quad(T\ge1),\\
      &\|\mathbf1_{M\le uq}(W_q-V_q(1))\|
                             \le C u h_X(q)\qquad(0<u\le1).
 \end{aligned}}                                                     \tag{2}
$$
常数除共同前件外可依赖 $\chi,\sigma,\alpha$，不依赖 $X,q,T$。允许把 (1) 同时作横反射并取平均，此时最后一行的调制改成 $\mu(\cos(qx))$。高静止自旋的消去在 (1) 是精确的。$\Lambda$ 上的结论只为尾估计。

按 $q^{-1}$ 作长度单位，将 $X$ 换成 $\sigma_{-\log q}X$，质量、长度、位置变成 $M/q,q\Lambda,qx$，磁嵌入对应的波范数除以 $h_X(q)$，参见 t16x [质心窄窗的换元](../../20261211-ising-kac-fold/generator/central.md#把磁源换成窄窗)或直接由磁质量公式。以下证 $q=1$，省去下标，此时 $h_X(1)=1$。

## 保持支撑的多项式

定义
$$
 F_j(x)=e^x\,{}_1F_1(3-j;6;-2x)
         =\sum_{n=0}^\infty a_n(j)x^n,\qquad
       {}_1F_1(a;6;y)=\sum_{l\ge0}\frac{(a)_l}{(6)_l\,l!}y^l.
$$
这里 $(a)_l$ 是升阶乘。由级数的相邻项递推，
$$
 \begin{aligned}
    xF_j''+6F_j'-(x+2j)F_j&=0,\qquad a_0=1,\quad a_{-1}=0,\\
       n(n+5)a_n(j)&=2j a_{n-1}(j)+a_{n-2}(j)\qquad(n\ge1).
 \end{aligned}                                                      \tag{3}
$$
所以 $F_{-j}(x)=F_j(-x)$。每个 $a_n$ 是与 $n$ 同奇偶、次数至多 $n$ 的实多项式，且
$$
      |a_n(j)|\le\frac{(2|j|+n)^n}{(n!)^2}\quad(n\ge1).
$$
按 (3) 归纳即可，两项相对右边之和至多
$2|j|/(2|j|+n)+n^2/(2|j|+n)^2\le1$。从而
$$
                 D_n=n!(-i M)^n a_n(S)
$$
仅含 $\mathcal J$ 与 $M^2$ 的非负整数次幂。对有全部所需谱图且长度支在 $[0,r]$ 的向量，这些多项式保持该支撑。$\mathcal J$ 用所引转动支撑，$M^2$ 用余弦波在零处的二阶差商。每一步的质量和自旋域将由下文的共同截尾估计给出。

## 高自旋精确相消

令 $V_n=V^{(n)}(1)/n!$。将证明
$$
              W=\sum_{n=0}^\infty D_n\chi(M)V_n .                 \tag{4}
$$
先记 $D=1+M$。有共同常数 $b>0,C>0$ 使
$$
 \begin{aligned}
    \|e^{b |S|/D^2} V_n\| &\le C^{n+1},\\
    \|e^{b |S|/(D^2+\tau^2)} V(1/2+i\tau)\|
                   &\le C(1+|\tau|)^C .
 \end{aligned}                                                      \tag{5}
$$
确实按[转动支撑稿 (5) 之前](../../20261211-conformal-locality/midpoint/direction.md#截去极点的余弦尾)，在 $\Re s>1/4$ 提出
$$
       \left(\frac{s-1+i\operatorname{sgn}(j)M}
                       {s+1/2+i\operatorname{sgn}(j)M}\right)^{|j|-2}
$$
于全部 $|j|\ge3$ 行。先限有界自旋和正紧质量带，除以 $(1+s)^N$ 后用最大模，界不依截断。该 Blaschke 因子的底数在 $|s-1|\le1/8$ 及 $s=1/2+i\tau$ 的模平方距一分别至少为常数乘 $D^{-2},(D^2+\tau^2)^{-1}$。第一份再用 Cauchy，按谱穷尽得 (5)。

对任意 $H\ge1$ 有
$$
             n!|a_n(j)|e^{-b |j|/H}\le C_1^{n+1}H^n .
                                                                    \tag{6}
$$
这是 (3) 后的上盖配合 $n!\ge(n/e)^n$，常数可依赖 $b$。故在 $M\le c_0$ 由 (5)–(6) 取 $c_0$ 足够小，(4) 逐项范数至多 $C_\chi 2^{-n}$。不使用静止自旋截断的极限交换。

对固定 $j$ 行，(4) 的作用是将 $F_j(-iM\partial_s)$ 用在 $V(s)$ 后取 $s=1$。$j\ge3$ 时，$F_j(x)$ 为 $e^x$ 乘次数 $j-3$ 的多项式，所以只读 $s=1-iM$ 的零至 $j-3$ 阶导数，均为零。$j\le-3$ 时用对称性。其余五行中
$$
                    F_j(x)=\int_{-1}^1 e^{a x}p_j(a)\,da .
$$
令 $y=(1-a)/2$，分布为参数 $(3-j,3+j)$ 的 Beta 律，按矩展开即可。所有逐行计算都在小质量带上，移点和有限次求导合法。故有 (4) 及 (1)。零附近 $\chi=1$，由 (6) 保留一份小质量因子，去掉 $n=0$ 后各项总和在 $M\le u$ 上为 $O(u)$。这也证明 (2) 的低质量式。

## 同时截去两份长尾

这里用 (4) 的前若干项，先在**未投自旋**的输入上截去长尾。取 $\sigma$ 阶实偶 Gevrey 函数 $\eta$，在 $[-1/2,1/2]$ 恒为一，支在 $[-1,1]$。对 $T\ge1$ 写
$$
 \begin{aligned}
    V_T(s)&= A_1 J\left[\int_0^\infty
                 \eta(t/T)e^{-st}\frac{\sin(tm)}m\,dt\right],
            & V_{n,T}&=V_T^{(n)}(1)/n!,\\
    \chi_T&=\mathcal F[\eta(\cdot/T)\mathcal F^{-1}\chi].
 \end{aligned}
$$
$\sin(tm)/m=\int_0^t\cos(rm)dr$，故由磁余弦支撑，$V_{n,T}$ 的长度支在 $[0,T]$。尖点可用支撑留余量的偶近似单位逼近，因为上述积分对大 $m$ 由两次分部为 $O_{n,T}((1+m)^{-2})$。$A_1$ 不改变此支撑。因 $\chi_T$ 的 Fourier 支撑，$\chi_T(M)V_{n,T}$ 的长度支在 $[0,2T]$。

给出阶数可变时的误差。某常数 $C_2$ 下有
$$
    \|D_n\chi(M)V_n-D_n\chi_T(M)V_{n,T}\|
       \le C_2^{n+1}(n!)^{C_2}e^{-c T^{1/\sigma}}.                  \tag{7}
$$
先由紧支 Gevrey 窗的 Fourier 尾得到
$$
    \sup_M D^l|\chi(M)-\chi_T(M)|
                  \le C^{l+1}(l!)^{C}e^{-cT^{1/\sigma}},\qquad
    \sup_M D^l|\chi_T(M)|\le C^{l+1}(l!)^{C}.
$$
具体地，对 $M^a\chi(M)$ 在支撑上作任意次微分，$M^a$ 的导数用固定复邻域的 Cauchy 上盖，$a$ 只多付 $C^{a+1}$。对其 Fourier 变换分部并优化阶数，得到 $\partial_t^a\mathcal F^{-1}\chi$ 至多 $C^{a+1}e^{-c|t|^{1/\sigma}}$。再对截尾乘积求 $l$ 次导数并取一次范数即可。用 (5) 第一行和 (6)，$V_n$ 上替换 $\chi$ 只需 $l=3n$。

对另一份，记 $\zeta_s(t)=\mathbf1_{t>0}(1-\eta(t/T))e^{-(s-1/2)t}$，
$\widehat\zeta_s(\tau)=\int e^{i\tau t}\zeta_s(t)dt$。在 $|s-1|=1/8$，
$$
       V(s)-V_T(s)=\int\widehat\zeta_s(\tau)
                             V(1/2+i\tau)\frac{d\tau}{2\pi},\quad
       \int (1+|\tau|)^l|\widehat\zeta_s(\tau)|d\tau
                  \le C^{l+1}(l!)^{C}e^{-cT}.
$$
第一式用 Laplace 积分和 Fourier 反演；第二式只需分部 $l+2$ 次，指数的实衰减至少 $3/8$，且 $t\ge T/2$。按 (5) 第二行与 (6)，$D_n$ 的代价至多为 $C^{n+1}D^{3n}(1+|\tau|)^{2n}$ 乘去指数后的向量范数。结合 $\chi_T$ 上盖，$s$ 的 Cauchy 公式给 $8^n$，得到 (7)。这些估计可先在共同谱截断后使用，再由闭性撤截断。同时也证明 $\chi_T(M)V_{n,T}$ 属于 $M,S$ 的全部有限多项式共同域，因固定阶的额外幂只多付上述固定阶数的代价。

因此 $D_n\chi_T(M)V_{n,T}$ 确实支于长度 $[0,2T]$。令 $N=\lfloor T^\alpha\rfloor$，在 (4) 中只保留 $n\le N$ 并作两份替换。总误差为
$$
 C 2^{-N}+C^{N+1}(N!)^C e^{-c T^{1/\sigma}}
                           \le C' e^{-c' T^\alpha}.
$$
这证明 (2) 第一行。高 $M$ 和高 $|S|$ 是用同一图估计一起撤掉，过程中没有在长度带上叠加质量或自旋锐投影。

## 未取得的接口

按 t16x [全一首项下的低质量余项](../../20261211-ising-kac-fold/generator/central.md#前提)，若在整个伸缩不变集上全部等虚度首项为一，则 (1) 的横反射平均和 $\Phi=J1$ 在 $M\le uq$ 上相差至多 $C u^{\eta'}h_X(uq)$，取某个共同 $\eta'>0$ 即可，因 $u h_X(q)\le C u^{1-\delta_+}h_X(uq)$。这里尚未把 (2) 的长度尾和有限自旋两者合并成 06 [短长度 (1)](../../20261211-c4-06-exterior-response/disk/short.md#低质量首项)所需的同一硬交。即便能做到这一步，只取输入预解质量和位置调制频率相等，也没有在固定输入质量和调制频率趋于无穷时给出 t16w [红外测试 (2)](../../20261211-conformal-locality/light/residue.md#单个长度窗)所需的一致上盖。

## 任意阶预解导数与错开两种参数

令 $k=0,1,\ldots$，$b_k=3+k$。对 $|j|<b_k$，取 $p_{j,k}(a)$ 正比于 $(1+a)^{b_k-1+j}(1-a)^{b_k-1-j}$ 的概率密度。固定 $0<\varepsilon<1/2$。将 $\chi$ 的支撑上限改为只依赖 $\varepsilon$ 和共同前提的充分小正常数。定义
$$
     W_{q,k}=\chi(M/q)\sum_{|j|<b_k}P_j
          \int_{-1}^1 p_{j,k}(a)
                \frac{V_q^{(k)}(1-iMa/q)}{k!}\,da ,
              \qquad V_{q,k}=V_q^{(k)}(1)/k!.
$$
于是 $W_{q,0}=W_q$。存在不依赖 $k,q,X$ 的常数（可依赖 $\varepsilon,\chi,\alpha,\sigma$），对 $0<u\le1$ 有
$$
 \boxed{\begin{aligned}
    \|e^{c(q\Lambda)^\alpha}W_{q,k}\|
          &\le C(1-\varepsilon)^{-k} h_X(q),\\
    \|\mathbf1_{M\le uq}(W_{q,k}-V_{q,k})\|
          &\le C u(1-\varepsilon)^{-k}h_X(q).
 \end{aligned}}                                                     \tag{8}
$$
多项式保长度的论证给指数图上盖，只要将尾估计的指数常数减小后分单位段求和。

具体地，仍只需 $q=1$。将 (3) 的 $F_j$ 改成
$F_{j,k}(x)=e^x{}_1F_1(b_k-j;2b_k;-2x)$，则递推中 $n(n+5)$ 改为 $n(n+2b_k-1)$，(6) 不变。用 $V^{(k)}(s)/k!$ 替代 $V(s)$，当 $j\ge b_k$ 时读出的最高导数是 $k+j-b_k=j-3$，故高行仍全消。负行同理。新的第 $n$ 份输入为 $V^{(k+n)}(1)/(k!n!)$。在 $|s-1|=1-\varepsilon/2$ 的圆周上做 $k$ 次导数、再在 $|s-1|\le\varepsilon/4$ 做 $n$ 次导数，即在 (5) 第一行多付 $(1-\varepsilon)^{-k}$，其余常数和 Blaschke 指数可依赖 $\varepsilon$。这里第一份 Cauchy 圆围住小圆片，核的距离至少 $1-3\varepsilon/4$。Blaschke 分界直线改为 $\Re s=\varepsilon/8$，相应底数的分母改为 $s+1-\varepsilon/4+i\operatorname{sgn}(j)M$。在截尾段将直线 $1/2+i\tau$ 改为 $\varepsilon/4+i\tau$，$\zeta_s$ 中保留的指数衰减率至少 $\varepsilon/4$。这样 (7) 的常数改为可依赖 $\varepsilon$，另多付 $(1-\varepsilon)^{-k}$，没有对截尾函数作 $k$ 次分部。即得 (8)。

特别地，对 $|s-1|<1-\varepsilon$，
$$
            W_q(s)=\sum_{k\ge0}(s-1)^k W_{q,k}
$$
在上述伸缩指数图内全纯，且到 $k=N$ 的部分和仅用 $|S|\le N+2$。余项的图范数至多 $C h_X(q)\theta^{N+1}/(1-\theta)$，$\theta=|s-1|/(1-\varepsilon)$。按 (8)，
$$
       \|\mathbf1_{M\le uq}(W_q(s)-V_q(s))\|
                 \le C u h_X(q)/(1-\theta).
$$
故任一固定 $0<s<2$ 的低质量首项均可由这族解析波读出。此处对 $s\downarrow0$ 不一致。特别是让 $s$ 与 $1/q$ 同阶时，不能直接以固定角阶的费用估计这份和。

## 只用角零点时的阶数限制

下述局限只针对按全纯变量逐行线性操作、且只使用指定零点的做法。先取最简单的一族形式乘子 $G_j(-iM\partial_s)$，在 $s=1$ 取值。要求对每个 $n$，$[x^n]G_j(x)$ 是与 $n$ 同奇偶、次数至多 $n$ 的 $j$ 多项式。要求 $G_j(0)=1$。如果对每个 $j\ge3$ 和每一份在 $1-iM$ 有至少 $j-2$ 阶零的解析芽，操作都给零，则
$$
                           G_j(x)=F_j(x).
$$
这一点在多项式测试的层次已成立。事实上对固定 $j\ge3$，操作在多项式上须是 $1-iM$ 点零至 $j-3$ 阶导数的组合。在形式指数测试上比较系数即得 $e^{-x}G_j(x)$ 是至多 $j-3$ 次的多项式。若已确定第 $n$ 次以前各项，则在 $j=3,4,\ldots,n+2$ 的 $n$ 处，$[x^n]G_j$ 全被上述消去条件确定。其多项式形式是 $j^{n\bmod 2}$ 乘 $j^2$ 的至多 $\lfloor n/2\rfloor$ 次多项式。$n\ge1$ 时取这些值即唯一，由 (3) 已有解。

再允许任意正整数预算 $J_0\ge2$、任意线性操作 $L_{j,M}$。设对每个固定 $j$，在多项式测试上当 $M\downarrow0$ 有同一个极限 $L_0$，且要求对每个 $j>J_0$ 上述零点条件都足以保证该行输出为零。则 $L_0$ 在多项式测试上只读 $1$ 点的零到 $J_0-2$ 阶导数。确实，取 $j=J_0+1$，作用于 $(s-1+iM)^{J_0-1}p(s)$，逐项取极限就得到
$$
                  L_0[(s-1)^{J_0-1}p(s)]=0 .
$$
(8) 取 $|S|\le k+2$，恰使极限操作能读第 $k$ 阶导数。这也说明以固定角预算和上述线性消去规则，不能在 $M=0$ 的首项上直接将虚度换到另一实点。没有排除使用其它物理关系、非线性组合或非一致质量极限的办法。

## 同一份短长度逼近还控制两种图

对于 (1) 的 $W_q$，在证明 (7) 时选出的**同一列**逼近 $W_{q,T}$ 支在 $\Lambda\le 2T/q$。令 $\rho=1/\sigma$，$\theta=\rho/(2+\rho)$。有 $c,C>0$ 使
$$
  \boxed{\quad
   \|e^{c[(M/q)^\rho+|S|^\theta]}(W_q-W_{q,T})\|
                         \le C h_X(q)e^{-cT^\alpha}.
        \quad}                                                       \tag{9}
$$
因此近似量虽有 $|S|>2$ 部分，其对任一固定次数的转动、质量多项式也指数小。此处的顺序为先作保长度的逼近，再检查该近似量的谱尾。

仍只需 $q=1$。在 (7) 的两个分部估计中，保留 Gevrey 阶数得
$$
 \begin{aligned}
     |\chi_T(M)-\chi(M)|&\le C e^{-c(T^\rho+M^\rho)},\\
     |\widehat\zeta_s(\tau)|&\le C e^{-c(T+|\tau|^\rho)} .
 \end{aligned}
$$
确实第一份在分部 $l$ 次后，截尾函数的每个导数项费用至多 $C^{l+1}(l!)^\sigma$，余下的 $\partial_t^a\mathcal F^{-1}\chi$ 已有对 $a$ 仅指数的共同尾界。第二份用指数函数和同一 Gevrey 窗的导数界。对 $l$ 取常数乘相应频率的 $1/\sigma$ 次幂即可。又对 $y\ge0$，
$$
        |j|^\theta
       \le C\left(1+y^\rho+
                              \frac{|j|}{1+y^2}\right),
$$
因在 $|j|\le(1+y)^{2+\rho}$ 和其反面分别用右边前两项和最后一项。取 $y=M+|\tau|$，故 (5) 的指数和上述两份 Gevrey 衰减可各留一半支付 (9) 的正指数，其余一半仍给 (7) 的估计。对 (4) 的未截断原项尾，取 $c_0$ 再小到用 (5) 一半指数仍有 $C_\chi 2^{-n}$ 的界。于是同一 $N=\lfloor T^\alpha\rfloor$ 给 (9)。对 (8) 的固定 $k$ 也成立，常数可依 $k$。未将 $W_{q,T}$ 本身当成有限静止自旋波。

## 保留任意有限个低质量阶

在 (8) 上可有限三角消去。给定 $k\ge0$ 和整数 $N\ge1$，存在只用 $|S|\le k+N+1$ 的 $W_{q,k,N}$，有同一类型的长度尾和
$$
       \|\mathbf1_{M\le uq}(W_{q,k,N}-V_{q,k})\|
                      \le C_{k,N} u^N h_X(q)\qquad(0<u\le1).
                                                                   \tag{10}
$$
具体在 $q=1$ 时令 $D_{k,l}=(-iM)^l a_l^{(k)}(S)(k+l)!/k!$，$a_l^{(k)}$ 是 (8) 中 $F_{j,k}$ 的第 $l$ 个系数。置
$$
     \widetilde W_{k,1}=W_{1,k},\qquad
     \widetilde W_{k,N}=W_{1,k}-\sum_{l=1}^{N-1}D_{k,l} \widetilde W_{k+l,N-l} .
$$
这里 $\widetilde W_{k,N}=W_{1,k,N}$。由 (9) 和转动局部性，每个有限乘积仍有相同类型长度尾。对低质量误差用 (4) 的第 $k$ 阶版本，
$W_{1,k}=\sum_{l\ge0}D_{k,l}\chi(M)V_{1,k+l}$。在 $M\le u$ 且 $\chi=1$ 上，$l\ge N$ 的尾即为 $O_{k,N}(u^N)$，保留 (5) 的一部分自旋指数后也成立。对有限多项 $D_{k,l}$ 分别留 $u^l$，其自旋多项式用余下的指数吸收，按递推即证 (10)。在全部有限步骤可先按 $k+N$ 取同一个足够小的窗，再做上述构造。换单位后 $M$ 换为 $M/q$。特别首项 $k=0$ 可保留任意固定阶精度，代价为相应的有限自旋数，未给 $N$ 一致的费用。
