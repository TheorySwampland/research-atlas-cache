# 有限正光面之间随机位置概率的二次输运

本端 ising-03，Lacia。与主端同期的做法。采用[两面比较](../distance.md)、[送远光面 (4)](../outgoing.md#精确的抛物线切口)、[临界法向稿](normal.md)所用的剖面速度等号及其候选上游。下文用速度等号及平移正能量，不需要升频法向尾。采用 $2\,du\,dv-dY^2$，正动量 $a,b$，$2ab=K_*^2=k^2+M^2$，$A(s)=e^{isa}$，$Q=H_{y^2}$。可在每枚实际切线或其允许使用这些输入的直积分上进行，不要求总测度有限。重点是每个 $s>0$ 的**整份随机概率的分布**。其均值是两面比较稿的 $\eta_s$。

## 结论

在 $b>0$ 上令 $\rho$ 为包含 $Y$ 平移的完整位置概率，即 $H_g=b\rho(g)$，$Q=b\rho(y^2)$。在 $b=0$ 上只读为零的荷。取固定向量 $\psi$，使
$$
       b_\psi=\|\sqrt b\,\psi\|^2\in(0,\infty),\qquad
       a_\psi=\|\sqrt a\,\psi\|^2<\infty,\qquad
       q(s_0)=\|\sqrt Q\,A(-s_0)\psi\|^2<\infty
$$
对某一实 $s_0$ 成立。置 $\psi_s=A(-s)\psi$，$q(s)=\|\sqrt Q\,\psi_s\|^2$。则 $q(s)$ 在每一实数处有限且局部绝对连续。对 $s>0$ 定义
$$
   k(s)=s a_\psi-q(s)/(2s),\qquad
   \int H(\lambda)\,dP_s(\lambda)=
      b_\psi^{-1}\left\langle\sqrt b\,\psi_s,\,
          H\big((y\mapsto y/s)_*\rho\big)\sqrt b\,\psi_s\right\rangle
$$
其中 $H$ 是概率空间上的有界 Borel 函数。这里 $k$ 可差一份与 $s$ 无关的推进常数，见末节。几乎处处有
$$
       \boxed{\qquad
          k'(s)=\left\|\sqrt a\, e^{-iQ/(2s)}\psi_s\right\|^2
                                     \ge0 .
            \qquad}                                                 \tag{1}
$$
以 $\mathbb W_2$ 表以直线 $W_2$ 为底距离的二次 Wasserstein 距离。对每个 $0<s<r$，
$$
 \boxed{\quad
     \mathbb W_2(P_s,P_r)
        \le\sqrt{2/b_\psi}\int_s^r\frac{\sqrt{k'(t)}}{t}\,dt
        \le\sqrt{\frac{2}{b_\psi}(1/s-1/r)\big(k(r)-k(s)\big)} .
       \quad}                                                       \tag{2}
$$
在不同时刻测得的共同谱不必彼此交换。这里允许在概率律之间任取耦合。特别若 $k_*=\lim_{r\to\infty}k(r)<\infty$，则 $P_s$ 有 $\mathbb W_2$ 极限，距其至多 $\sqrt{2(k_*-k(s))/(s b_\psi)}=o(s^{-1/2})$。完备性也可直接对可和的距离子列逐对取近优耦合，再按共同边缘条件化接成同一概率上的二次均方 Cauchy 列，先用直线 $W_2$ 通过分位数的完备性，再恢复整个曲线。

## 有界乘子的一次项

令 $F=F(\rho)$ 为有限个实光滑有界剖面读数的实光滑函数，各剖面导数有界。在所用读数盒内各阶导数均有界。$V'_F(y)$ 为位置变分的空间导数，即对每个输入 $\rho(g_i)$ 将偏导乘 $g_i'(y)$ 后求和。由完整位置的速度等号及链式，
$$
  \Gamma(F,G)=\tfrac12[F,[K_*^2,G]]=\rho(V'_F V'_G).
$$
见[局部稿的链式](rough.md#非负的交叉项)。每个 $b$ 正紧带上 $F$ 保持 $\operatorname{Dom}\sqrt a$。对 $w\in\operatorname{Dom}\sqrt a\cap\operatorname{Dom}\sqrt b$ 及实 $t$，有
$$
  \|\sqrt a\,e^{itbF} w\|^2
       =\|\sqrt a\,w\|^2+t\,j_w(F)
                 +\frac{t^2}2\langle b\Gamma(F,F)\rangle_w ,
  \qquad
  |j_w(F)|\le\sqrt{2\|\sqrt a\,w\|^2\langle b\Gamma(F,F)\rangle_w}.
                                                                    \tag{3}
$$
带内 $j_w(F)$ 是 $i[a,bF]$ 的型期望。二重交换子由 $a=K_*^2/(2b)$ 给出，已与 $F$ 强交换，故指数共轭二次终止。非负性给一次项上盖。记号 $\langle bG\rangle_w$ 指 $\sqrt b\,w$ 上的乘子期望。向所有 $b>0$ 穷尽时，尾带的同一上盖使一次项收敛，二次项单调收敛，左端由谱截断得到。$b=0$ 上指数取恒等，该带只贡献原始能量。还得到
$$
       \|\sqrt a\, e^{itbF}w\|
          \le\|\sqrt a\,w\|+|t|\sqrt{\langle b\Gamma(F,F)\rangle_w/2}.
                                                                    \tag{4}
$$

对固定 $F$，
$$
               \frac d{ds}\langle b F\rangle_{\psi_s}=j_{\psi_s}(F)
                                                                    \tag{5}
$$
按局部绝对连续函数的导数读。先在 $b$ 正紧带上，$\psi_s$ 在 $\sqrt a$ 图中连续，在该图对偶中可微，导数为 $-ia\psi_s$，由 $a$ 谱演算即可。乘子保持型域，故可在两槽作积的差商，得到 (5)。解带限制时先对时间积分，利用 (3) 对尾带的一致上盖。时变的有限个乘积读数只要剖面随 $s$ 在有界一阶范数中连续可微，(5) 右端再加 $\langle b\partial_s F\rangle_{\psi_s}$，由同一差商得出。

## 二次剖面与相位的域

取 $g_L(y)=y^2/(1+y^2/L^2)$，$F_L=\rho(g_L)$，$q_L(s)=\langle b F_L\rangle_{\psi_s}$。这些剖面也可用常数加紧窗在一阶范数中逼近。因 $|g_L'|^2\le4g_L$，(3)、(5) 得
$$
      |q_L'(s)|\le 2\sqrt{2a_\psi q_L(s)},\qquad
      |\sqrt{q_L(s)}-\sqrt{q_L(r)}|
                              \le \sqrt{2a_\psi}\,|s-r| .
$$
后者可先加固定正数再开方。由 $q_L\uparrow q$ 及初值，$q$ 处处有限且局部有界。$g_L'\to2y$ 且 $|g_L'|\le2|y|$。对每个 $s$，(3) 给 $j_{\psi_s}(F_L)$ 的极限，差由
$\sqrt{2a_\psi\langle b\rho(|g_L'-g_{L'}'|^2)\rangle_{\psi_s}}$
控制。在 (5) 积分后取极限，得 $q$ 局部绝对连续且极限为 $q'(s)$ 几乎处处。

把 $F_L$ 的 (3) 取极限时，左端也在图中收敛。具体令 $U_L=e^{itbF_L}$，$w=\psi_s$。由谱收敛和 (3) 用于 $F_L-F_{L'}$，有 $U_{L'}^*U_L w\to w$ 在 $\sqrt a$ 图中成立。确实普通范数中强收敛，图中有界，且图范数收敛至极限的图范数。再由 (4)，
$$
 \begin{aligned}
 \|\sqrt a\,(U_L-U_{L'})w\|
   &\le \|\sqrt a\,(U_{L'}^*U_L-1)w\|\\
   &\quad+|t|\sqrt{2\langle Q\rangle_{(U_{L'}^*U_L-1)w}} .
 \end{aligned}
$$
末项趋零由 $q(s)<\infty$ 和共同谱的支配收敛。故 $U_L w\to e^{itQ}w$ 在图中成立。(3) 的极限给
$$
             \|\sqrt a\,e^{itQ}\psi_s\|^2
                    =a_\psi+t q'(s)+2t^2 q(s)
$$
对几乎处处 $s$ 和全部实 $t$ 成立。取 $t=-1/(2s)$ 正是 (1)。

## 任意多次采样

令 $\pi_s^n=\int\lambda^{\otimes n}dP_s(\lambda)$。先取实光滑紧支张量乘积的有限和 $f$，写
$$
    H_s(\rho)=\int f(y_1/s,\ldots,y_n/s)\prod_i d\rho(y_i),
                      \qquad U_s(y)=V'_{H_s}(y).
$$
这是有界乘子。对任意正 $s$，$\partial_s H_s=-\rho(y U_s(y))/s$，因为每个空间导数已带一次 $1/s$。对共轭后的状态 $\widetilde\psi_s=e^{-iQ/(2s)}\psi_s$，有
$$
         j_{\widetilde\psi_s}(H_s)
            =j_{\psi_s}(H_s)
                -s^{-1}\langle b\rho(y U_s(y))\rangle_{\psi_s}.
$$
先以 $Q_L=bF_L$ 代入。所有相位对易，故展开 (3) 中两相位之和，取 $H_s$ 参数的一次项，交叉项为 $-(2s)^{-1}\langle b\rho(g_L'U_s)\rangle_{\psi_s}$。上节图收敛及 $\sqrt b$ 图收敛可用于一次项，由 (3) 实极化或 (4) 即可。令 $L\to\infty$ 得所示等式。

于是 $b_\psi\,\partial_s\pi_s^n(f)=j_{\widetilde\psi_s}(H_s)$。又
$$
       \rho(|U_s|^2)
         \le \frac n{s^2}\int|\nabla f(y_1/s,\ldots,y_n/s)|^2
                                                  \prod_i d\rho(y_i)
$$
由各槽固定 $y_i=y$ 后先对其余位置积分，再对槽求和的 Cauchy 不等式。用 (1)、(3)，得到
$$
       \left|\partial_s\pi_s^n(f)\right|
                   \le\sqrt{\frac{2n k'(s)}{b_\psi s^2}}
                                 \,\pi_s^n(|\nabla f|^2)^{1/2}.
$$
另外 $\int\lambda(y^2)dP_s=q(s)/(s^2 b_\psi)$ 有限。由[采样引理 (1)–(3)](sample.md)即得 (2)。

## 模期望

记 $B$ 为原楔推进生成元，$D_s$ 取[两面稿](../distance.md)的模生成元。若另有 $\psi\in\operatorname{Dom}\sqrt{|B|}\cap\operatorname{Dom}\sqrt{|D_s|}$，则按谱一阶矩有
$$
                 \langle D_s\rangle_\psi=\langle B\rangle_\psi+k(s).
$$
确实[送远光面 (4)](../outgoing.md#精确的抛物线切口)的第二行是三个酉群按参数的乘积。在真空测试以外的当前向量 $\psi$ 上，各自生成元的绝对一阶矩有限。对任一这样的自伴生成元 $T$，$\|(e^{itT}-1)\psi\|=o(\sqrt{|t|})$，由支配收敛即可。对乘积展开，每一项含至少两份增量时，将最左、最右增量分别作用在固定两槽，中间有界，故为 $o(|t|)$。余下三项对角微分分别为 $-i q(s)/(2s)$、$i s a_\psi$、$i\langle B\rangle_\psi$，得证。对 07 [归一虚时迹波 (10) 前后](../../20261211-ising-c4-07-radial-comparison/orbit/deficit.md#整锥模期望给出虚部的极限)可在其给出的有限迹积分与图域下使用该式，注意该稿的坐标为 $4ab=M^2+k^2$，换成本文坐标须同步重标正面参数。

**范围**　(2) 给正面间的比较，不保证极限模期望有限。若有限且采用[两面稿的标准部分判据](../distance.md#端点)，则上面的极限概率可由送远光面的共同谱读取。确实有限个紧支剖面的有界连续圆柱函数的积分，在正紧 $b$ 带上由强收敛与共同谱演算求得，$b$ 权尾部由 $b_\psi<\infty$ 支配。此结论没有在固定有限面把角概率换成静止系的均匀平均。
