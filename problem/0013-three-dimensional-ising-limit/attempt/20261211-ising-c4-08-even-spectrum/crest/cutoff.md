# 有限重数的一致端点估计

本端 ising-c2-08，Lacia。采用[高次质量矩](euler.md)的二位置分支和全部候选上游，特别 $T=iC:\mathcal V_A\to\mathcal N$ 有统一图界。沿用 $b_1=B_1-t,\ B_1=d+u,\ t=Td,\ \|d\|=1$。在 $d$ 所见的某个可测二位置角谱集 $\Omega$，假设可以分成可数个可测集，每个集的角空间均由 $A,T$ 保持，且两算子在其上有界。**不同集的上盖可以任意发散。** 在 $\Omega$ 上假设角纤维的重数几乎处处至多某个有限整数 $N$。

## 结论

在上述假设下，
$$
  \boxed{\quad
     \operatorname*{ess\,inf}_{\theta\in\Omega}\|b_1(\theta)\|>0,
      \qquad \int_{\{\theta(w)\in\Omega\}}\frac{\beta(w)}{w(1-w)}\,dw
                                                <\infty .
       \quad}                                                       \tag{1}
$$
第一项的实质是下界无需使用各块上 $\|A\|,\|T\|$ 的统一控制。第二项由[端点代价 (1)](euler.md#全部纤维的端点代价)立得。特别，若这样的集覆盖一端的全部充分小权重，则边缘位置三阶矩有限。若三阶矩发散而分块假设在全部角谱成立，则每个固定有限重数上盖所见的三阶尾有限。

证明先在有界质量函数上使用[调制极限 (6)](rank.md#先取一次项再缩谱)，把发散角块的影响扣到余项中。不同块之间不直接在高阶质量矩上取极限。$\Omega$ 上的分解只用于正长度紧段的微分式，不要求角块约化全局质量。

## 低角谱与高角谱

反设本质下确界为零。可取正测的可测集 $\Omega_j\subset\Omega$，各自位于一个有界角块及一个正密度角区间中，使 $\|b_1\|\to0$ 在这些集合上一致。进一步缩小并取子列，可要求下列性质。

* 纤维维数 $n\le N$ 固定。取可测实正交基使 $A$ 对角化，特征值按非降排列。
* 前 $r$ 份特征值有统一上盖 $K$，其余特征值至少为 $L_j\to\infty$。若 $r=n$，则没有高块。
* 以 $P$ 为前 $r$ 列的投影，$Q=I-P$。低块 $A_l=PAP,\ T_l=PTP,\ d_l=Pd$ 在该坐标下分别一致趋于固定有限矩阵 $A_*,T_*$ 及向量 $d_*$。

具体可先把每枚特征值 $\alpha$ 改为 $\alpha/(1+\alpha)$，在闭单位立方体取直径趋零的有限网格，选原像仍有正测的格，沿子列令格心收敛。极限为一的列给高块。可测基可按不同特征值的重数分层，用矩阵谱投影及固定顺序的 Gram–Schmidt 法取得。$T_l$ 的范数由图界及 $K$ 一致控制，故最后一项也可用相同的网格选择。以下误差均为各 $\Omega_j$ 上的一致估计，省略参数下标。

由[两列的角方程](rank.md#角纤维内的两列)及实斜对称，
$$
       A[d]=9/4,\qquad A[u]=25\|u\|^2/4,\qquad
                          u=t+b_1-d .
$$
$\|t\|$ 由统一图界控制，故 $\|u\|$ 有界，$r\ge1$ 且
$$
    \|Qd\|+\|Qu\|\le C L_j^{-1/2},\qquad
            \|Qt\|\le C L_j^{-1/2}+\|b_1\| .
$$
$\|PTQ\|=\|QTP\|\le C_K$ 也由低块的图界给出。令
$\delta_j=L_j^{-1/2}+\operatorname*{ess\,sup}_{\Omega_j}\|b_1\|$，无高块时第一项取零。则
$$
          \|d-d_l\|+\|B_1-T_l d_l\|\le C_K\delta_j .
                                                                    \tag{2}
$$
把低块嵌回原纤维时其余列补零。特别 $\|d_*\|=1$，投影 $(A-9/4+3T)d=0$ 后取极限得
$$
                       A_*d_*=\tfrac94 d_*-3T_*d_* .                \tag{3}
$$

## 一次高块修正

在 $x=\lambda$ 的正紧段使用
$$
       H=-\partial_x^2+\frac{A-1/4}{x^2}+T R,\qquad
       R=-\frac2x\partial_x+\frac1{x^2},\qquad
       H_l=-\partial_x^2+\frac{A_l-1/4}{x^2}+T_l R .
$$
$H_l$ 作用在低块。对紧支的低块光滑函数 $g$，令 $A_h$ 是高块的 $A$ 限制，
$$
                C_j g=-x^2 A_h^{-1}QT P\,R g,\qquad
                              \widetilde g=g+C_j g .
$$
无高块时令 $C_j=0$。高块方程中 $A_h C_jg/x^2$ 精确抵消 $QH g$。由图界，
$$
        \|A_h^{-1}QTP\|\le C_K/L_j,\qquad
                         \|T A_h^{-1}Q\|\le C/\sqrt{L_j} .
$$
因此当 $g$ 的支撑和前三阶导数有统一上盖时，
$$
        \|\widetilde g-g\|_{L^2(dx)}
           +\|H\widetilde g-H_lg\|_{L^2(dx)}
                              \le C_g L_j^{-1/2}.                  \tag{4}
$$
具体余项为 $-(C_jg)''-(C_jg)/(4x^2)+T R C_jg$。该估计逐纤维使用，允许 $g$ 的系数为角度的有界可测函数。每个固定 $j$ 在有界角块内，故相应紧支测试确在 $H$ 的普通域中，见[二重排除的紧段质量式](rank.md#角纤维内的两列)。

## 余弦的近似

固定实 $f\in C_c^\infty(0,\infty)$ 和任意整数 $k\ge1$，令
$$
              g_a=H_l^a(f d_l),\qquad 0\le a\le k+1 .
$$
这些函数及其固定阶导数在各自分块上有统一上盖。令
$$
     \zeta_{j,m}(\theta)
         =\frac{\mathbf1_{\Omega_j} e^{im\theta}}
                      {\sqrt{\sigma_d(\Omega_j)}} .
$$
在全 Hilbert 空间取
$$
      y(s)=\zeta_{j,m}\sum_{a=0}^k
                    \frac{(-1)^a s^{2a}}{(2a)!}\widetilde g_a .
$$
由 (4) 得
$$
 \begin{aligned}
      &\|y(0)-\zeta_{j,m} f d\|\le C\delta_j,\qquad y'(0)=0,\\
      &\|y''(s)+Hy(s)\|\le C_{f,k}(\delta_j+|s|^{2k})
                                                 \qquad(|s|\le1).
 \end{aligned}
$$
这里 $m$ 是整数角调制次数。各误差与 $m$ 无关，因紧支微分式只对 $x$ 求导。以 $\|\sin(s\mathsf M)/\mathsf M\|\le |s|$ 积分余项，再用 (4) 去掉高块修正，得到
$$
 \boxed{\quad
  \left\|\cos(s\mathsf M)(\zeta_{j,m} f d)-
      \zeta_{j,m}\sum_{a=0}^k\frac{(-1)^a s^{2a}}{(2a)!}g_a\right\|
        \le C_{f,k}(\delta_j+|s|^{2k+2}),\qquad |s|\le1 .
       \quad}                                                       \tag{5}
$$
只要求近似波本身紧支。真实演化可离开该角谱集，(5) 仍是全空间估计。

## 先固定时间再恢复质量矩

记 $W_f=f'd+fB_1/x$。对每个 $j,s$，以有界函数 $\Phi(z)=\cos(s\sqrt z)$，由[角调制的缩谱极限](rank.md#先取一次项再缩谱)有
$$
        \lim_{m\to\infty}\Re
            \langle\zeta_{j,m} W_f,\cos(s\mathsf M)
                                    \zeta_{j,m} f d\rangle=0 .
$$
可在取 $m$ 极限前用 (5)，并以 (2) 将 $W_f$ 换成 $f'd_l+f T_l d_l/x$，误差至多 $C_{f,k}(\delta_j+|s|^{2k+2})$。留下的多项式配对已与 $m$ 无关。再让 $j\to\infty$，由低块一致收敛，得到
$$
  \left|\sum_{a=0}^k\frac{(-1)^a s^{2a}}{(2a)!}
       \int\left\langle f'd_*+\frac f x T_*d_*,H_*^a(f d_*)\right\rangle dx
                          \right|\le C_{f,k}|s|^{2k+2},
$$
$H_*$ 为低块微分式代入 $A_*,T_*$。故所有系数为零。$k$ 任意，这正是[高次质量矩 (3)](euler.md#任意质量矩的标量式)在极限矩阵中取 $B_{1,*}=T_*d_*$。该稿[余项消失的矛盾](euler.md#若正交余项消失)只需有界矩阵、(3) 和这些矩式，因而迫使整函数 $\langle d_*,e^{-s T_*}d_*\rangle$ 在实轴等于 $\operatorname{sech}^2(s/2)$，矛盾。证得 (1)。

## 返回自旋和 Mellin 端点

若 $\Omega$ 的分块和统一有限重数条件覆盖 $d$ 的全部角谱，则
$$
     G(g)Z\in\operatorname{Dom}\mathsf M^2
              \quad(g\in C_c^\infty(\mathbb R^\times)),\qquad
      \sum_j |j|\|\Pi_j e\|^2<\infty,\qquad
                 \lim_{r\uparrow3/2}p(ir)=-D .
$$
末项采用[物理位置截断](window.md)的卷积输入，$D$ 为单份剪切谱系数。这里没有要求 $Cd=0$。

具体取 $P(\lambda)=p_\omega(g(\lambda y))$，其中 $p_\omega$ 为无量纲的二位置概率。由 (1) 已有 $\mathbb E X^3<\infty$。对任一光滑离零紧窗 $k$，条件 Cauchy 给
$$
   \int\left|p_\omega(y^2 k(\lambda y))\right|^2
                              \frac{d\lambda}{\lambda^2}\,d\sigma_d
       \le \int y^2\!\int |k(\lambda y)|^2\frac{d\lambda}{\lambda^2}d\rho(y)
       \le C_k\mathbb E X^3 .
$$
依次取 $k(x)=g(x)/x^2,g'(x)/x,g''(x)$，故 $P/\lambda^2,P'/\lambda,P''$ 对左边的测度均平方可积。又 $\|t\|^2=1/2$ 逐点成立。按[二位置质量式 (4)](binary.md#两个角方向与质量平方)，
$$
    H(PZ)=\frac\sigma\lambda
           \left[(-P''+2P'/\lambda)d-2(P'/\lambda)t\right] .
$$
先乘两端长度截断，截断的一、二阶导数分别以 $C/\lambda,C/\lambda^2$ 控制，误差由以上三份二次可积性趋零。固定长度紧段上的角截断可先按 (4) 去掉，因为该式没有角导数，故闭图给出全空间算子域。由[一般联络主项 (1)](../residue/phase.md)有 $g''(2S/m)e\in L^2(dm)$，取任意非零实偶紧窗并逐行换元即得半阶自旋。此处 $E\in L^2$ 已由图假设和[伸缩积分稿的角域](../../20261211-ising-c4-02-entropy/balance/virial.md#局部方程和可积性)给出。最后用物理位置截断稿的条件 (1) 即可。

**边界。** 这里未由有限重数本身推出角空间分块。特别当二位置纤维只在角算子的型边界出现时，不能直接把角算子写成该纤维的矩阵。统一有限重数用于在同一子列上把全部角特征值分成一致有界或一致发散的两组。
