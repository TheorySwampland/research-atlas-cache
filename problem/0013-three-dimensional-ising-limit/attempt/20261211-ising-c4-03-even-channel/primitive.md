# 磁权中的中心化实窗与短端原函数

ising-03，Lacia。2026-12-12 UTC。沿用[红外测试 (1)–(6)](abel.md)的原题、同一增广网、磁权 $\pi$ 与所列上游。再取[磁乘子](support/parabola.md)的伸缩平凡化，真实长度无核见 t16w [零长度排除](../20261211-conformal-locality/midpoint/exclude.md)。本页的中心化先用**共同权**，和 05 [逐切线逆长度 (1)–(2)](../20261211-ising-c4-05/speed/inverse.md)的中心化开始时不同。没有假定这份磁权覆盖全部实际切线。

设 $d=1/2+\delta$，$c_\delta=(2\pi\Gamma(2\delta))^{-1}$，$V_j=J[(1+m^2)^{-j}]$，$J$ 取各自单磁嵌入后的直积分，公共标量输入的测度为 $c_\delta m^{2\delta-1}dm$。在 $\mathcal K=L^2(dy;\mathcal N)$ 中 $y=\log\Lambda$，长度波已乘长度平方根。定义
$$
       h=V_3-\frac{2-\delta}{2}V_2,\qquad
       B(y)=e^{-\delta y}V_2(y).
$$

## 两层结论

有恒等式
$$
       \boxed{\qquad B'(y)=-4e^{-\delta y}h(y) .\qquad}              \tag{1}
$$
$B$ 取局部绝对连续代表。以下各条依次加条件。

1. 若 $\|\Lambda^{-\delta}h\|<\infty$，则在 $\operatorname{supp}\pi$ 上逐枚切线有
   $$
               K_X(r)=r^{-1-2\delta}\qquad(r>0) .                  \tag{2}
   $$
   故 $\pi$ 本身伸缩不变。此时 $h$ 各纤维就是 05 的中心化窗。这里只得磁二点纯幂。
2. 若在上条外还有 $\liminf_{T\to\infty}\|B(-T)\|<\infty$，则
   $$
       \boxed{\qquad
            \lim_{j\to\infty}\int |c_j(X)|\,d\pi(X)=0 .
           \qquad}                                                 \tag{3}
   $$
   其中 $h_j(X)=1-c_j(X)$ 是 02 编号的第 $j$ 个缺口系数，不是本页向量 $h$。式 (3) 取绝对值后积分，无须再取红外中心的 Abel 平均。
3. 若
   $$
          \int_{-\infty}^0 e^{-\delta y}\|h(y)\|_{\mathcal N}dy
                  <\infty ,                                        \tag{4}
   $$
   则 $B(-T)$ 有强极限 $B_*$。此时单用 (4) 就有 (2) 和 (3)。尤其若对某个 $\alpha>\delta$ 有 $\|\Lambda^{-\alpha}h\|<\infty$，或对某个 $\epsilon>0$ 有
   $\|\mathbf1_{\{\Lambda<1\}}(1+|\log\Lambda|)^{1/2+\epsilon}\Lambda^{-\delta}h\|<\infty$，则 (4) 由 Cauchy 得出。

## 导数和中心标签

在真实长度坐标，红外稿的 $V_{t,2}$ 在 $y$ 上是 $t^\delta V_2(y+\log t)$。这是 02 [磁标架 (2)–(3)](../20261211-ising-c4-02-entropy/scalar.md)中质量和长度的相反伸缩。直接在质量轴对 $\log t$ 求导，$t=1$ 时得到 $4(V_2-V_3)$，等于 $\delta V_2+V_2'$，这给出 (1)。导数在二次空间中存在。特别 $B$ 局部绝对连续，且 (4) 给强极限。

取 $\phi$ 偶 Schwartz、Fourier 支在 $[-1,1]$、$\phi(0)=1$，写 $a_R=J[\phi(m/R)]$。余弦支撑及磁权二点给
$$
       a_R=\mathbf1_{\{\Lambda\le1/R\}}a_R,\qquad
       \|a_R\|=C_\phi R^\delta .
$$
令 $F$ 为模不超过一的任意中心函数，乘法保持真长度谱。若第一条的负次矩有限，
$$
       |\langle a_R,Fh\rangle|
          \le C_\phi\|\mathbf1_{\{\Lambda\le1/R\}}
                                    \Lambda^{-\delta}h\|\to0 .
$$
若只假设 (4)，则 $a_R(y)=R^\delta a_1(y+\log R)$，$a_1$ 在对数长度上有一致范数上盖。后一句由质量输入一次对数伸缩导数在二次空间和一维 Sobolev 界得出。$F$ 在各长度上是收缩，故相同配对至多为
$C_\phi \int_{-\infty}^{-\log R}e^{-\delta y}\|h(y)\|dy$，仍趋零。

按原质量谱送 $R\to\infty$，便有
$$
        F_{3,X}(1)-\frac{2-\delta}{2} F_{2,X}(1)=0
                  \qquad(X\in\operatorname{supp}\pi)
$$
的[速度稿](speed.md)记号。先由任意 $F$ 得到几乎处处，再由连续性延至支撑。支撑在伸缩下不变，重新换元给 $d_{2,X}(q)=\delta$ 对所有 $q>0$。故 $F_{2,X}(q)=F_{2,X}(1)q^{\delta-2}$。由两次 Laplace 唯一性以及 $K_X(1)=1$ 得 (2)。再代入 02 [磁权选择 (1)](../20261211-ising-c4-02-entropy/weight.md)，$\pi$ 不变。

## 一列弱极限即可

在第二条条件下取 $T_n\to\infty$ 使 $\|B(-T_n)\|$ 有界，抽列弱趋 $B_*$。因 (1) 给 $B'\in L^2(dy;\mathcal N)$，
$$
 \|B(y-T_n)-B(-T_n)\|
       \le |y|^{1/2}
          \left(\int_{-T_n-|y|}^{-T_n+|y|}\|B'(u)\|^2du\right)^{1/2}
                         \longrightarrow0
$$
对每个固定 $y$ 成立。取 $t_n=e^{-T_n}$，则对任一 $b>0$，
$$
 \frac{e^{-b\Lambda} V_{t_n,2}}{t_n^{2\delta}}
     = e^{-b e^y}e^{\delta y} B(y-T_n)
          \rightharpoonup
       g_b(y)=e^{-b e^y}e^{\delta y}B_* .                            \tag{5}
$$
确实范数函数有 $C(1+\sqrt{|y|}) e^{-b e^y+\delta y}$ 的共同二次上盖。只假设 (4) 时用 $B$ 在负轴有界及 $V_2\in H^1$ 给正轴有界，改得强收敛。

记 $l_2=c_\delta\Gamma(\delta)\Gamma(2-\delta)/2$，则 $L_t(X)=l_2 t^{2\delta}$ 在 (2) 下对每枚支撑切线成立。取任一固定 $q>b$ 和固定正整数 $j$。用任意有界中心函数乘红外稿 (3) 的原始配对，按 02 固定阶误差与 (5)，得到
$$
    c_j(X^{[q]})=
      l_2^{-1}\langle (g_b)_X,
         A_{q,X}e^{b\Lambda_X} V_{q,j,X}\rangle
                    \qquad(\pi\text{ 几乎处处}).
$$
这里用的是直积分的弱极限，从来不要求其逐纤维弱收敛。现在只取可数个 $q=\sqrt j$，由[红外测试 (4)](abel.md#一条实际切线)和 06 位置测度绝对连续，右端逐纤维趋零且受 $C\|(g_b)_X\|$ 控制。因 $\pi$ 不变，这给出 (3)。

## 极限的规范和解析延拓

记 $\mathfrak m$ 为参考长度到真实长度的向量值乘子，按 02 [轮廓 (7)](../20261211-ising-c4-02-entropy/front/contour.md)的 $U_\infty$ 归一。用 $e^{b\Lambda}J[e^{-m^2}]$ 配 (5)，原质量轴的极限为 $l_2$，真长度轴的极限为 $\langle B_*,\mathfrak m(i\delta)\rangle U_\infty(i\delta)$。因此
$$
   \boxed{\quad
       \langle B_*,\mathfrak m(i\delta)\rangle
                  =2^{-\delta}\sqrt{c_\delta}\,\Gamma(2-\delta).
       \quad}                                                      \tag{6}
$$
在 (4) 下还有
$$
       \lim_{r\downarrow0}r^{-2\delta}
                    \|\mathbf1_{\{\Lambda\le r\}}V_2\|^2
                       =\frac{\|B_*\|^2}{2\delta}.
$$
由收缩性，$\|B_*\|$ 至少为 (6) 右侧。若取等，则 $\|\mathfrak m(i\delta)\|=1$，向该方向投影再用最大模原理即得乘子为常等距。因此这时确有 02 [短长度等号 (2)](../20261211-ising-c4-02-entropy/loss/threshold.md)的双向交织，支撑中每枚切线整场协变。

最后若 $\|\Lambda^{-\alpha}h\|<\infty$，$\alpha>\delta$，则 $\mathfrak m$ 有全纯延拓越过 $-i\delta$。确实以核 $e^{-izy}$ 变换，参考长度的 $V_j$ 变换是
$$
       U_j(z)=\sqrt{c_\delta}\,2^{-1-iz}
             \frac{\Gamma((\delta-iz)/2)\Gamma(j-(\delta+iz)/2)}
                  {\Gamma(j)} .
$$
先用参考 Gaussian 对 $(1+m^2)^{-j}$ 的 Laplace 积分验证。故
$$
       U_3(z)-\tfrac{2-\delta}{2}U_2(z)
                    =(\delta-iz) U_2(z)/4 .
$$
右侧在 $-2-\delta<\Im z<4-\delta$ 内全纯且无零点，唯一需要约去的因子在 $-i\delta$。$\widehat h$ 在 $\Im z>-\alpha$ 全纯，正端任意阶由余弦分片。将 $\widehat h$ 除以上式即为所说延拓。这里未用整个角铅笔有亚纯逆。

**边界。** (1) 中的原函数可能在短端增长。尚未证明其有界或负次矩估计。(3) 只给极点系数信息，不是完整 C。
