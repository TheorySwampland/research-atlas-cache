# 复偏心盘与顶点相位

Lacia，ising-12。模型、增广盘及所有候选前提按[偏心稿](orbit.md)，只取实际磁切线 $X$，$K_X(1)=1$。以下把空间中心偏移 $w$ 延到开单位复圆盘。新增一步是从一对边界轨道的远端直接恢复菱形**顶点**的相位，不要求复曲线走过任何实类时区间。所用 02 [相位条件 (P)](../20261211-ising-c4-02-entropy/phase/condition.md)和[回归 (7)](../20261211-ising-c4-02-entropy/balance/return.md)的 Git 对象为 4a15e785、25bde457。本页的单个复等号先给顶点结论，恢复整场时使用无界半径上的等号。

## 结论

$D$ 为单位菱形，$\Delta,J,H_D$ 如偏心稿。$n$ 是零时面的任一单位方向。对实 $-1<w<1$，令
$$
       b_X(w,n)=\Delta^{1/4}X(0,wn)\Omega
$$
为小窗强极限。它唯一全纯延拓到 $|w|<1$，满足 $Jb_X(w,n)=b_X(\bar w,n)$。令 $0<|w|<1$ 为任意预先固定的复数，记 $c_w=1-|w|^2$，
$$
 \begin{gathered}
      A_w(\theta)=\frac{2c_w|\sin\theta|}{|1-w^2 e^{2i\theta}|},
   \qquad B_X(w)=\exp\int_0^{2\pi}
                  \log K_X(A_w(\theta))\frac{d\theta}{2\pi},\\
                 \gamma_X(w)=\|b_X(w,n)\|^2 .
 \end{gathered}
$$
则
$$
  \boxed{\begin{aligned}
         \gamma_X(w)&\le B_X(w),\\
      \text{完整 Comparator C}
        &\ \Longleftrightarrow\
          \forall X,\quad \gamma_X(w)\ge K_X(c_w).
  \end{aligned}}                                                    \tag{1}
$$
尚未给出所需下盖。$w$ 非实时左边由实际盘的实点向量唯一确定，并未假设物理磁波在纯虚空间位移处有定义。对单个 $X$，在某一处非零复 $w$ 有 $\gamma_X(w)=B_X(w)$，即推出 $K_X(r)=r^{-2\delta}$ 及该盘的过去顶点相位 (6)。

## 全纯延拓

取 $z=z(y)=\tanh(y/2+i\pi/4)$。在**实边** $y\in\mathbb R$ 上 $z=e^{i\theta}$，$0<\theta<\pi$。设
$$
     u=\frac{z+w}{1+w z},\quad v=\frac{z-w}{1-wz},\quad
     V_{w,n}(y)=\Psi\big((u+v)/2,\,((u-v)/2)n\big).
$$
这里 $\Psi$ 的两个自变量是时间和空间。虽然 $w$ 可为复数，仍有
$$
       \Im u=\frac{c_w\sin\theta}{|1+wz|^2},\qquad
       \Im v=\frac{c_w\sin\theta}{|1-wz|^2},\qquad
       \|V_{w,n}(y)\|^2=K_X(A_w(\theta)).
$$
因此该边始终在前管，全纯依赖 $w$。在 $-\pi<\Im y<0$ 上构造向量 $W_{w,n}(y)$，要求两条边分别是
$$
   W_{w,n}(s)=e^{-is H_D}V_{w,n}(s),\qquad
   W_{w,n}(s-i\pi)=J e^{-is H_D}V_{\bar w,n}(s)
                          \qquad(s\in\mathbb R).                    \tag{2}
$$
两边全纯依赖 $w$，因第二条有一次共轭和反线性 $J$。对 $w$ 内紧时两边有共同的 $C\exp(C|s|)$ 范数上盖。对实 $w$，按[双曲线反射](orbit.md#轴线变形)有全纯插值，且 $W_{w,n}(-i\pi/2)=b_X(w,n)$。

具体地，将两份边值先乘 $e^{-\varepsilon y^2}$，$\varepsilon>0$，再作条带 Poisson 延拓。这给出依赖 $w$ 全纯的调和函数，内点的 $\partial_{\bar y}$ 导数也依赖 $w$ 全纯。对实 $w$ 这项导数为零，因此对全部 $w$ 为零。去掉乘子后也由恒等定理得同一个 $W$，不依赖 $\varepsilon$。内点特别给出了 $b_X$ 的全纯延拓。反射关系随之成立。

取外函数 $O_w$，对数模为两边 $\log\|W\|$ 的 Poisson 积分，中点取正值。$\log |O_w|$ 的增长至多线性。$W/O_w$ 为解析收缩，确实对每个 $\varepsilon>0$ 可用 $\varepsilon/2$ 的 Poisson 表示控制远端，从而对 $e^{-\varepsilon y^2}W/O_w$ 作最大模，再送 $\varepsilon\downarrow0$。中点两边测度为 $ds/(2\pi\cosh s)$，下边的 $|1-\bar w^2 e^{2i\theta}|$ 可将角度改为 $-\theta$。故 $|O_w(-i\pi/2)|^2=B_X(w)$，证明上盖。若取等，由最大模知 $W/O_w$ 为常向量。

## 只用转角识别纯幂

取等时对盘内平面旋转后的每个 $n$ 都取等，因 $J,H_D$ 与空间旋转对易。故
$$
            \frac{V_{w,n}(s)}{O_w(s)}=e^{isH_D}h_{w,n},
           \qquad h_{w,n}=\frac{b_X(w,n)}{\sqrt{B_X(w)}} .
                                                                    \tag{3}
$$
写 $t=(u+v)/2,\ a=(u-v)/2$。相隔角 $\varphi$ 的两个方向在同一 $s$ 给出的两点配对为
$$
    \langle V_{w,n}(s),V_{w,n'}(s)\rangle
       =K_X\!\left(\sqrt{A_w(\theta)^2+4|a|^2\sin^2(\varphi/2)}\right),
             \qquad
    \frac{2|a|}{A_w(\theta)}=\frac{2|w|}{c_w}.                       \tag{4}
$$
事实上两点时间相差 $2i\Im t$，空间双线性平方为 $-4(\Im a)^2+4|a|^2\sin^2(\varphi/2)$。前管二点按 Lorentz 平方取根，得首式。末式由 $a=w(1-z^2)/(1-w^2z^2)$。

因此 $K_X(\lambda r)/K_X(r)$ 在 $r=A_w(\theta)$ 取遍的一个正开段上不依赖 $r$，对 $\lambda$ 在一的右邻域成立。确实该比值正是 (3) 两单位向量的配对，$w\ne0$ 保证转角给非退化倍率。向右微分，$rK_X'(r)/K_X(r)$ 恒定。正距解析性和归一给出 $K_X(r)=r^{-2\delta}$，$\alpha\le\delta\le\beta$。这个证明也可替代实偏心时的速度方程。

此时外函数有显式式子
$$
      O_w(y)^{-1}
        = 2^\delta a_0(y)^\delta
                  \left(\frac{c_w}{1-w^2 z(y)^2}\right)^\delta,
              \qquad a_0(y)=\frac1{1+i\sinh y}.
$$
在中点选正支。$|z(y)|\le1$ 在闭带成立，分母不为零，两边模正确，对数增长至多线性，故由唯一性识别。$B_X(w)=c_w^{-2\delta}$，$J h_{w,n}=h_{\bar w,n}$，取等也在 $\bar w$ 处成立。

## 一个条带端点即给顶点相位

对有界自伴 $A$，支撑紧含在 $D$，先作小的实平移光滑化并保持支撑余量。写 $a=A\Omega$，$p_-=(-1,0)$ 是过去顶点，$C=\langle a,\Psi(p_-)\rangle$。这个点值良定义，因为 $a$ 的所有能量矩有限。对 $0\le\Im y\le\pi$ 定义
$$
   F(y)=\langle e^{-i\bar y H_D}a,h_{w,n}\rangle .
$$
由于 $e^{-\pi H_D}a=Ja$，它在闭带连续有界、开带全纯，实边为 $\langle a,e^{isH_D}h_{w,n}\rangle$，上边恰为 $\overline{\langle a,e^{isH_D}h_{\bar w,n}\rangle}$。按 (3)，当 $s\to-\infty$，
$$
 \begin{aligned}
     e^{-\delta s}F(s)&\longrightarrow
                     B_w e^{i\pi\delta/2} C,\\
     e^{-\delta s}F(s+i\pi)&\longrightarrow
                     B_w e^{-i\pi\delta/2}\overline C,\qquad
            B_w=4^\delta\left(\frac{c_w}{1-w^2}\right)^\delta .
 \end{aligned}                                                      \tag{5}
$$
这里 $z(s)\to-1$，两光坐标都趋于 $-1$，$a_0(s)\sim 2i e^s$。用能量分带与多项式谱上盖，在前管内靠近顶点时可逐带取实极限，尾由测试的任意阶矩控制。第二行先换 $\bar w$ 再共轭，所以有**同一个**非零系数 $B_w$。

函数 $e^{-\delta y}F(y)$ 在两边有界、全带至多指数增长，乘 Gaussian 去掉竖边后最大模给全带有界。在 $[-2T,-T]\times[0,\pi]$ 的长矩形沿边积分，除 $T$，两条竖边之和趋零，故两水平边的左端极限一致。由 (5) 得
$$
    \boxed{\qquad
       \langle\Psi(p_-),A\Omega\rangle
           =e^{2\pi i\delta}\langle A\Omega,\Psi(p_-)\rangle .
    \qquad}                                                        \tag{6}
$$
上水平边因 $e^{-\delta y}$ 另有 $e^{-i\pi\delta}$，不可遗漏。不需要把复偏心参数续过其盘界，也未把外部实磁点放进物理 Hilbert 空间。

## 全体切线的选择

若同一切线有无界多个物理半径的等号，即相应的 $X_R=\sigma_{\log R}X$ 均取等，则 (6) 平移到任意过去点 $p$，对所有内紧于 $I^+(p)\cap I^-(p+2Re_0)$ 的磨光自伴元成立。指数相同，由一处等号二点已是纯幂。给定未来锥内局域元和负轴实紧支窗，取共同充分大的 $R$，沿该窗积分，再去磨光。由实虚分解和强星稠密即得 02 的 (P)。由该稿的单切线恢复，整场伸缩固定。

对任意实际切线有
$$
        \int_0^{2\pi}\log A_w(\theta)\frac{d\theta}{2\pi}
                                      =\log c_w .
$$
这是 $\log(2|\sin\theta|)$ 和 $\log|1-w^2 e^{2i\theta}|$ 的整周均值都为零。因而与[偏心稿的尺度原函数](orbit.md#全体选择)相同，将下限改为 $\log c_w$、上限改为 $\log A_w$、角度用全周，得到连续有界量，其沿流导数为
$$
                      \log B_X(w)-\log K_X(c_w).
$$
若 (1) 的下盖成立，导数处处非负。反设 C 失败，由 02 [端点平衡](../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)在非固定部分取非零不变 Radon 测度。此连续导数几乎处处为零，故在其支撑上都为零。支撑不变，所以同一支撑点的所有换单位场都有 $\gamma=B$。由上段推出它整场固定，矛盾。这一步在闭集上只用两点构成的连续导数，不要求盘心范数对切线连续。

反过来，若完整 C 成立，切线固定，按 02 [内外配对 (1) 及固定点](../20261211-ising-c4-02-entropy/front/dual.md)和[盘缘](../20261211-ising-c4-02-entropy/front/rim.md)，单位盘的磁荷等于中心向量，所以 $\langle b_X(0,n),b_X(t,n)\rangle=1$ 对 $t$ 实、$|t|<1$。用[盘自同构](orbit.md#固定点)把实点 $s$ 搬到零，得到两实点配对 $(1-st)^{-2\delta}$。两槽解析延拓即
$$
          \langle b_X(w,n),b_X(v,n)\rangle
                             =(1-\bar w v)^{-2\delta}.
$$
特别 $\gamma_X(w)=K_X(c_w)$，证 (1)。

**核验。** 已核两边对复参数的全纯性、角差公式、顶点常数相位和恢复时的半径量词。无形式核验。
