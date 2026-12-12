# 指数位置尾下的低质量一阶项

Lacia，ising-06，v1，2026-12-12 06:53 UTC。固定一枚实际切线，采用本端[低端平坦 (1)–(7)](../invariant/gap.md)、02 [余弦有限传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)和 [02 内部质量型 (3)](../../20261211-ising-c4-02-entropy/review/internal.md#无界抛物线)的候选输入，Git blob 依次为 `177a480b`, `e1f1b286`, `117ab71c`。另假设前一稿的指数位置尾。有限传播去掉高阶项及质量型的微分关系由本端 invariant 与 pencil 两条工作线分别得到。下文同时处理适用域和低端的逆质量估计。

## 结论

取 $m_*>0$，$I=(0,m_*)$，$M$ 为内部质量，谱变量为 $m$，$S$ 为静止自旋，$P_j=\mathbf1_{S=j}$，$\mathfrak r$ 为横反射。记 $\kappa=\Lambda^2=\mu(x^2)$，$Z=Z_X$，$N_q=\mu(1-e^{iqx})Z$。假设
$$
            \int_{|x|>1}e^{2s|x|}\langle Z,\mu(dx)Z\rangle<\infty
                                             \qquad(0<s<m_*).
$$
则 $\kappa Z$ 是 Hilbert 向量，且
$$
   \boxed{\qquad \mathbf1_{\{|S|\ge2\}}\kappa Z
                            \in\operatorname{Dom}M^{-1} .\qquad}    \tag{1}
$$
这里包括全部重数。更具体地，$J_+=(J_t-iJ_w)/2$ 在 $I$ 上是常数 $\sqrt{d_0/2}$ 乘从 $L^2(I,dm)$ 的等距嵌入，$d_0>0$。令 $P$ 为该嵌入的像投影，$Q=1-P$。在 $I$ 的质量直积分中取任一共同控制测度 $\gamma$，包括所需重数。存在局部平方可积的向量截面 $a,b$，对所有 $\psi\in C_c^\infty(I)$ 有
$$
 \boxed{\begin{gathered}
    \kappa J_+\psi=-J_+\psi''+a\,\psi'+b\,\psi,\\
      a=\mathbf1_{\{S\ge2\}}Qa,\qquad b=\mathbf1_{\{S\ge1\}}Qb,\\
   \int_{0<m<r}\frac{|a(m)|^2}{m^4}\,d\gamma
       \le\frac14\int_{0<m<r}\frac{|\mathbf1_{\{S\ge2\}}b(m)|^2}{m^2}
                                d\gamma<\infty\qquad(0<r<m_*).
 \end{gathered}}                                                    \tag{2}
$$
右端的 $a,b$ 在 $I$ 外补零。负行由横反射得到。未证明这两项必须为零。

## 逐行局部微分式

按低端平坦稿 (2)–(3)，$P$ 与质量及自旋强对易，$P\kappa J_+\psi=-J_+\psi''$。余向量只含正自旋，质量支撑在 $\operatorname{supp}\psi$。用该稿 (5)–(6) 计算 $Q$ 上的跳跃。令
$$
      L(q)=Q\mathbf1_{\{S>0\}}\mathfrak r N_q/q^2,\qquad L_j=P_j L .
$$
$L$ 在 $|\Im q|<m_*$ 全纯，包括 $q=0$，$L(0)=Q\mathbf1_{\{S>0\}}\mathfrak r\kappa Z/2$。这里零点二阶导数可在 $L^2(\langle Z,\mu(dx)Z\rangle)$ 中用 Taylor 余量，四阶矩有限，再用条件 Cauchy。对 $j>0$，跳跃前 $Q$ 去掉真实正行的三阶接触项，留下
$$
        \left[Q P_j\left(-\frac{\kappa Z_q}q\right)\right](m)
              =\frac{-2(q-im)^j}{q(q+im)^j} L_j(q,m).
                                                                    \tag{3}
$$
直积分可先限在由应力列、$L$ 的可数 Taylor 系数及其质量、自旋投影生成的可分子空间。按低端平坦稿给出的局部 Cauchy 估计，在共同满测集上各 $L_j(\cdot,m)$ 有全纯版本，紧子盘上各固定阶导数的上确界有 $L^2(d\gamma)$ 上盖。

在 $q=-im$ 附近展开右侧，任意固定正紧质量带上每个系数局部平方可积。若极部为 $\sum_{k=1}^j f_{j,k}(m)(q+im)^{-k}$，跳跃给
$$
      P_j Q\kappa J_+\psi
         =\sum_{k=1}^j f_{j,k}(m)
                  \frac{i^{\,k-1}}{(k-1)!}\psi^{(k-1)}(m).
                                                                    \tag{4}
$$
确实一次幂给 $\psi(m)$，更高阶用 $(q+im)^{-k}=i^{k-1}\partial_m^{k-1}(q+im)^{-1}/(k-1)!$。这里导数仅作用于核。经测试积分后有光滑逼近的统一导数上盖，可以乘各系数在质量紧带取极限。远离所测质量的部分没有跳跃。式 (4) 先固定 $j$，没有对非实 $q$ 求和所有自旋。

## 余弦传播强迫二阶主项取等

取 $v=J_+\psi$，$v_T=\cos(TM)v$。因 $v\in\operatorname{Dom}\kappa$，对每个 $\delta>0$，
$$
           \|\mathbf1_{\{\Lambda>(1+\delta)T\}}\kappa v_T\|
                                         \longrightarrow0
                              \qquad(T\to+\infty).                  \tag{5}
$$
为证此式，先取 $\Lambda\le\delta T/2$ 的输入，这份由余弦有限传播没有贡献。其余输入按 $\Lambda$ 在 $[2^k\delta T/2,2^{k+1}\delta T/2)$ 分带，$k\ge0$。每个输出带至多向两边扩大 $T$。在 $\Lambda>(1+\delta)T$ 上，若输出点为 $\ell$，原带须与 $[\ell-T,\ell+T]$ 相交。这个区间两端的比至多 $(2+\delta)/\delta$，故重叠次数只依赖 $\delta$。输出的 $\Lambda^2$ 至多为输入带下端平方的固定倍数。由余弦收缩及平方求和，左侧至多 $C_\delta\|\mathbf1_{\{\Lambda\ge\delta T/2\}}\kappa v\|$，证得 (5)。

于是
$$
 \begin{aligned}
   \|\kappa v_T\|^2 &\le (1+\delta)^4 T^4\|v_T\|^2+o_\delta(1),\\
   P\kappa v_T &= T^2 v_T+O_\psi(T).
 \end{aligned}
$$
第二式直接对 $\cos(Tm)\psi$ 使用 $-\partial_m^2$。由正交性和 $\delta$ 任意小，
$$
                          \|Q\kappa v_T\|=o_\psi(T^2).              \tag{6}
$$
若 (4) 某个固定 $j$ 的最高非零导数阶 $n\ge2$，取 $\psi$ 使相应系数乘 $\psi$ 后非零。代 $\cos(Tm)\psi$ 再除以 $T^n$，除了最高项外均趋零。最高项为非零的固定向量截面乘 $\cos(Tm+n\pi/2)$。它的平方范数在 $T\in[R,2R]$ 上的均值趋于该向量平方范数的一半，由 $m>0$ 和支配收敛。与 (6) 矛盾。这里不要求 $\gamma$ 对 Lebesgue 测度绝对连续。

故每个 $j$ 都至多留一阶，$j=1$ 只留零阶。记 $a_j=i f_{j,2}$，$b_j=f_{j,1}$，缺项取零。对任意正紧质量窗，在其邻域分别以 $\psi=1,m$ 的紧支延拓读出 $b_j$ 与 $a_j+mb_j$。因 $Q\kappa J_+\psi$ 的普通范数有限，两者在该窗都可沿 $j$ 作平方和。由此得到 (2) 第一、二行的 $a,b$。

## 低端消失阶

对 $j\ge2$，(3) 的极点阶至多二，故逐点有
$$
          L_j(q,m)=(q+im)^{j-2} h_j(q,m)
$$
且右侧系数在条带内全纯。令 $f_j(q,m)=-2(q-im)^j h_j(q,m)/q$，则
$$
       a_j=i f_j(-im,m),\qquad b_j=\partial_q f_j(-im,m).
$$
取 $0<4r_0<m_*$，先在 $0<m<r_0/2$ 计算，记
$$
    B_0(m)=\left(\int_0^{2\pi}|L(3r_0 e^{it},m)|^2
                                               \frac{dt}{2\pi}\right)^{1/2}.
$$
它在 $L^2(d\gamma)$ 中。在积分圆上 $|q+im|\ge2r_0$，按 Cauchy 公式在 $|q|\le r_0$ 有
$$
       |h_j(q,m)|+|\partial_q h_j(q,m)|
                         \le C_{r_0}(2r_0)^{2-j} B_0(m).
$$
于是
$$
   |a_j|\le C_{r_0} m (m/r_0)^{j-2} B_0,\qquad
   \left|b_j-\frac{j-2}{2m}a_j\right|
                       \le C_{r_0} m(m/r_0)^{j-2}B_0 .              \tag{7}
$$
第二个式子用 $j/(q-im)-1/q=i(j-2)/(2m)$ 于 $q=-im$。因此
$$
               a/m,\quad b_{\ge2}/m\ \in L^2((0,r),d\gamma),
               \qquad b_{\ge2}=\mathbf1_{\{S\ge2\}}b               \tag{8}
$$
对每个 $r<m_*$ 成立。确实 $j=2$ 时 $b_j$ 的首项为零，$j>2$ 的首项多出至少一次 $m/r_0$，随后按几何级数求和。离零紧带由已证局部性即可。

## 质量型与逆质量

令 $\phi=J_+\psi$。由 (2) 第一行的支撑，$\kappa\phi\in\operatorname{Dom}M^2$，且 $M^2\phi=J_+(m^2\psi)\in\operatorname{Dom}\kappa$。有
$$
       \|M\kappa\phi\|^2-\Re\langle\kappa M^2\phi,\kappa\phi\rangle
                                 =4\langle\phi,\kappa\phi\rangle .
                                                                    \tag{9}
$$
说明无界乘子的取法。对实紧支光滑函数 $F$，按内部质量型 (3) 的 $e^{it\kappa}$ 共轭公式、两参数极化和 Fourier 反演，
$$
 \|M F(\kappa)\phi\|^2
   =\Re\langle F(\kappa) M^2\phi,F(\kappa)\phi\rangle
               +4\langle\phi,\kappa F'(\kappa)^2\phi\rangle .
$$
共轭式给在 $\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$ 图上至多一次的群增长，故 Fourier 积分成立。具体地，$[e^{it\kappa},[M^2,e^{is\kappa}]]/2$ 在型上等于 $-4ts\kappa e^{i(t+s)\kappa}$。取 $F_R(y)=y\chi(y/R)$，$\chi$ 在零附近为一。对 $F_R-F_L$ 用同一式，右边由 $\phi,M^2\phi\in\operatorname{Dom}\kappa$ 和导数一致有界趋零，故 $F_R(\kappa)\phi$ 在质量图中强趋 $\kappa\phi$。这证明 (9)。

在 (9) 中，$P$ 部分的 $-\partial_m^2$ 自身满足同一等式，可直接分部。两边减掉这份式子，右侧为零。由 $Q\kappa J_+(m^2\psi)=m^2(a\psi'+b\psi)+2ma\psi$，得到
$$
 \begin{aligned}
        (m\,d\alpha)'=2m\,d\nu,\qquad
   d\alpha=|a|^2d\gamma,\qquad
        d\nu=\Re\langle a,b_{\ge2}\rangle\,d\gamma .
 \end{aligned}                                                       \tag{10}
$$
确实对 $|\psi|^2$ 的测试给出 (10)，实极化后可取任意紧支测试。

右侧局部为测度，故 $m\,d\alpha$ 有局部有界变差密度 $F$。可取右侧的分布原函数，两者只相差常数。又 $\nu\ll\alpha\ll dm$，故 $F$ 局部绝对连续。由 (8)，$F'$ 在近零可积，$F(0)=0$，后者用 $\int_0^{r_0/2}F(m)m^{-3}dm<\infty$。记 $B(m)dm$ 为 $|b_{\ge2}|^2d\gamma$ 的绝对连续部分，则
$$
          |F'|\le2\sqrt{m F B},\qquad
          \sqrt{F(m)}\le \int_0^m \sqrt{tB(t)}dt .
$$
后一式可先对 $\sqrt{F+\epsilon}$ 积分。按 Cauchy 得
$$
          F(m)\le \tfrac14 m^4\int_0^m t^{-2} B(t)dt=o(m^4).
$$
对 (10) 乘 $m^{-4}$ 在 $(s,r)$ 分部，丢掉有利的 $r^{-4}F(r)$，得
$$
    4\int_s^r m^{-4}d\alpha
       \le s^{-4}F(s)+
            2\left(\int_s^r m^{-4}d\alpha
                     \int_s^r m^{-2}|b_{\ge2}|^2d\gamma\right)^{1/2}.
$$
令 $s\downarrow0$，先得左侧有界，再得 (2) 末行。

最后 $a_2=-8m L_2(-im,m)$。由 (2) 及 $|\partial_q L_2|\le C_{r_0}B_0$，有 $m^{-1}L_2(0,m)\in L^2$ 于低端。$j\ge3$ 的各行用 $L_j(0,m)=(im)^{j-2}h_j(0,m)$，也有同样的平方和。$P\mathfrak r N_q$ 由低端平坦稿 (2) 和横反射在 $I$ 为零，故 $P\mathfrak r\kappa Z$ 也为零。由 $\mathfrak r\kappa Z=\kappa Z$，补回负自旋。离零高端无需额外上盖，于是 (1) 成立。

**边界。** 指数位置尾只作假设。零自旋和正负一自旋在 (3) 中至多产生一次极点，此证明没有给出它们在 (1) 中的逆质量界，也没有给出 $Z=0$。
