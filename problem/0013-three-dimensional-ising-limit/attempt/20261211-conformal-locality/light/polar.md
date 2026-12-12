# 两种剪切极化的磁质量反演

在单枚实际切线上使用[负转移方程 (3)](../marginal/transport.md)的坐标、外部测试和正规化，以及 06 的[半圆盘稿 (1)–(9)](../../20261211-c4-06-exterior-response/recovery/disk.md)、02 的[逐切线接触 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md)及其上游候选输入。此处推广[余弦反演](wave.md)，用真实剪切的两行保留一个任意非零实横动量 $q$。所有外磁质量都可单独读取。

## 结论

记 $N$ 为磁质量，$J$ 为物理单磁嵌入，$M$ 为应力质量，$S$ 为静止自旋，$\mathcal J=MS$。用 $y$ 表内部位置以免与磁点的横向间距 $x$ 混淆。令
$$
 \begin{aligned}
    Z_{-q}
       &=J_t\!\left[\frac{M^2}{M^2+q^2}\right]
                    -J_w\!\left[\frac{qM}{M^2+q^2}\right],\\
    A_q&=J^*\mu(e^{iqy})J,\qquad f_a(N)=e^{-aN^2},\\
    s&=(1-w)/w,\qquad l=wx^2/4 .
 \end{aligned}
$$
$J_t,J_w$ 是真实剪切两行的嵌入。取实偶光滑紧支窗的 Fourier 变换 $H$，$H(0)=1$，在[负转移方程 (3)](../marginal/transport.md#定义及频率约定)中将第一槽 $S_e$ 换成
$$
             S_{e,q}=\frac{H(eM)}{H(ieq)} Z_{-q}.
$$
固定 $q\ne0$，只取 $e$ 充分小。$Z_{-q}$ 单独按正长度侧的局部向量读，$S_{e,q}$ 是普通质量光滑波。相应的负转移分布在 $0<w<1,\ x>0$ 的紧片上对所有充分小的 $e$ 相同，记为 $F_q(w,x,t)$。$t$ 是外磁质量余弦参数。

在 $L^2(\rho_X)$ 定义
$$
 \boxed{\quad
  \Pi_q(w,x;N)=\frac{\sqrt\pi}{2} w^{3/2}
        \int_0^\infty a^{-5/2}
            e^{-l/a-(1-w)a q^2-asN^2}(A_q f_a)(N)\, da .
 \quad}                                                              \tag{1}
$$
有
$$
 \boxed{\quad
       F_q(w,x,t)=\int\cos(tN)\,\mathcal F_q(w,x;N)\,d\rho_X(N),
     \qquad
       \mathcal F_q(w,x;N)
           =-\frac{w}{2q^2}(\partial_w+iqx)^2\Pi_q(w,x;N).
 \quad}                                                              \tag{2}
$$
$\partial_w$ 固定 $x$。这给出一份只用压缩位置概率的公式。特别地，真实剪切侧可能有很多其它极化方向，只用了与磁点配对的投影。公式并不假定 $J$ 的像在位置概率下不变。

## 支撑和源

取 $H$ 的原像支在 $[-c,c]$。若偶函数 $U(M)$ 是半径 $R$ 以内的光滑余弦变换，则 $J_t[M^2 U]$ 的长度支在 $\Lambda\le R$。这由接触稿 (1) 的平台直接得出，因 $M^2 U$ 在零处取零。$J_w[M U]$ 由奇正弦支撑同样成立。两种支撑都可用光滑正长度截断检验。

因此在 $e,e'$ 足够小时，$S_{e,q}-S_{e',q}$ 的支撑在 $\Lambda\le c\max(e,e')$。具体地，
$$
           \frac{H(eM)/H(ieq)-H(e'M)/H(ie'q)}{M^2+q^2}
$$
的偶 Fourier 原像仍光滑且支在同一窗。分子原像与 $e^{\pm q y}$ 的积分为零，将它与 $e^{-|q||y|}/(2|q|)$ 卷积，在该窗两侧都精确为零，光滑性由分子原像给出。

此外，按 02 [自旋约定](../../20261211-ising-c4-02-entropy/balance/vector.md#时间标签的正规化)，正二行的 $J_w$ 是 $i$ 乘 $J_t$，负二行取反。故
$$
 \begin{split}
     (M^2+q^2) S_{e,q}
       &=(J_t[M^2H(eM)]-qJ_w[MH(eM)])/H(ieq),\\
     (\mathcal J+2iq) S_{e,q}
       &=-2i J_w[MH(eM)]/H(ieq) .
 \end{split}                                                         \tag{3}
$$
右端的长度支都在 $\Lambda\le ce$。按[负转移去源](../marginal/transport.md#负转移去掉接触源)，这些小长度波在所用内域给出的分布严格为零。这里 $b'=wb$，第一槽横位置 $Y=wx$ 在零和 $x$ 之间，转移至少减掉 $(1-w)b$ 的光向动量，故可用在零附近等于一、在 $Y$ 附近等于零的位移剖面作谱分离。稳定性及 (3) 在整个内域的齐次化由此成立。

## 自旋项

反向零旋转在第一槽的生成元为 $i(k\partial_b+a_{\rm phys}\partial_k)+\mathcal J/b$，$a_{\rm phys}=(M^2+k^2)/(2b)$，见[反向零旋转](../shellflux/turn.md)。第二槽用标量表示。仍以 $p=k'-wk$ 作相对横动量。把磁点放在原点，标量情况下的 Lie 导数是
$$
       \frac1{2wb}\left(2wp\partial_w+
                               (N^2+p^2-w^2 M^2)\partial_p\right).
$$
在 $i$ 乘这个 Lie 导数之外，核的左边还要作用 $\mathcal J/b$。这可以按向量核计算 $N_{\rm left}\phi-\phi N_{\rm right}=0$，两边的轨道导数在不变体积下都是散度零。将 $\mathcal J$ 移到第一槽，用 (3) 时该槽反线性，贡献为 $+2iq/b$。乘 $2wb/i$ 后的附加项为 $4wq$。对 $p$ 用 $e^{-ipx}$ 变换并除去 $i$，再用 (3) 的首行，得到
$$
 \boxed{\qquad
      2w\partial_w\partial_x F_q-\partial_x^2(xF_q)
             -x\partial_t^2 F_q+(xw^2q^2-4iwq)F_q=0 .
 \qquad}                                                             \tag{4}
$$
这些操作先用有质量和动量截断的核，再移回光滑测试。$H(eM)$ 快降，正质量谱的两行在 $M\downarrow0$ 都有线性累积上盖。横频变换中乘 $w^2 M^2$ 的项按 (3) 只在变换后用内域齐次化。与标量稿相同，所有偶阶 $t$ 导数在紧片上有共同的 $t$ 分布阶数上盖，所以 $t$ 光滑，初速度为零。

## 初位移

按[负转移稿的零时配对](../marginal/transport.md#零时值)，对 $t=0$ 可取外磁裸腿，第一槽是 $S_{e,q}$。因 $dw/w$ 的规范，按 06 的[剪切势 (5)、(8)–(9)](../../20261211-c4-06-exterior-response/recovery/disk.md#两个极化的消元)得
$$
 \begin{aligned}
       F_q(w,x,0)
            &=wx(A-V_{-q})\\
            &=-\frac{w}{2q^2}(\partial_w+iqx)^2\Pi_X(q;x,w) .
 \end{aligned}                                                       \tag{5}
$$
第一行中 $A$ 表 06 的 $\Lambda_{X,a}(x,xw)/2$，不是 (1) 的 $A_q$。确实把 $Z_{-q}$ 分成 $J_t1$ 减去 $J_t[q^2/(M^2+q^2)]+J_w[qM/(M^2+q^2)]$。第一项由半圆内的平台给 $A$，第二项按正阶图去掉 $H(eM)$ 后给 $V_{-q}$。图阶可选在 $2\beta-1$ 和 $1/2$ 之间，第二项在大 $M$ 至少按 $1/M$ 降。单位因子 $H(ieq)$ 趋一。第一行的 $x$ 来自 $dY=x\,dw$。在 06 的 $\Pi_X$ 公式中换元 $a=w/(4v)$，其中 $v$ 为原来的热积分变量，就有
$$
               \Pi_X(q;x,w)=\int\Pi_q(w,x;N)\,d\rho_X(N).
$$
这里仍用磁质量规范 $K_X(r)=(2\pi/r)\int e^{-rN}\,d\rho_X(N)$。

## 解方程

记 $L_j=2w\partial_w\partial_x-x\partial_x^2-j\partial_x+x(N^2+w^2q^2)$。有两个直接恒等式
$$
 \begin{aligned}
    L_4(w^{3/2}V(s,l))
             &=-xw^{3/2}\big(V_{sl}-(N^2+w^2q^2)V\big),\\
      (L_2-4iwq)\,w(\partial_w+iqx)^2
             &=w(\partial_w+iqx)^2 L_4 .
 \end{aligned}                                                       \tag{6}
$$
核对次式，可在左边先共轭 $e^{-iqwx}$，将 $\partial_w+iqx$ 变为 $\partial_w$。两边除去因子 $w$ 后即为
$$
  (2w\partial_w\partial_x-x\partial_x^2+xN^2
       -2iqw^2\partial_w-6iqw)\partial_w^2
   =\partial_w^2 (2w\partial_w\partial_x-x\partial_x^2
                -4\partial_x+xN^2-2iqw^2\partial_w+2iqw).
$$
式 (1) 去掉 $w^{3/2}$ 后，每个 $a$ 的指数因子都满足 $V_{sl}=(N^2+w^2q^2)V$，因为 $\partial_s(1-w)=w^2$。故 (6) 证明 (2) 的右边满足 (4)。在 $q\ne0$ 固定时，(1) 具有两端指数衰减，$A_q$ 的算子范数至多一。在 $w,x$ 内紧片，取任何阶的几何导数都只需多乘 $N,a,1/a$ 的有限次幂。按[标量反演 (6)](wave.md#收敛和解析性)可得
$$
       e^{c_0N}\partial_x^i\partial_w^j\Pi_q
               \in L^1(\rho_X)\cap L^2(\rho_X),
                \qquad 0\le c_0<x\sqrt{1-w}.
$$
因此余弦变换及初值均按普通积分成立。

最后，(4) 除去 $\sqrt w$ 并换 $s,l$ 坐标，与[标量式 (2)](wave.md)只有一个解析的零阶势之差。主符号及椭圆变形完全相同，由该页的非特征唯一性和 (5) 得 (2)。在磁质量轴作偶延拓即可单独读出每一份质量测试。没有使用 $d\rho_X$ 对 Lebesgue 测度的绝对连续性。

**范围**　本式将全部内部位置特征函数的磁压缩换成同一组负转移，不含 $x=0$ 的接触。它自身没有给出所需的[整场选择符号](../escape/length/README.md)。
