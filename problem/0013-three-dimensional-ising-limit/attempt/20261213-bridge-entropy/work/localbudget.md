# 局部磁速度的外部误差有精确可加的应力预算

## 1　定理

固定任一实际磁切线，$V$ 为 t16y [单腿速度 (1)–(4)][speed]，满足
$$
     \frac{d}{ds} E\Psi((\xi_s(f_i))_i)
               =-E\sum_i\Psi_i V_s(f_i),\qquad \xi_s(x)=\xi(e^s x).
$$
用该端[体迹式 (1)、(4)–(5)][bulk]、[局部误差 (1)–(7)][local]及其上游。另取[一阶响应稿](firstsign.md)、[互奇异稿](crosssingular.md) 和 05 [二次法向势 (1)][pot] 的候选前提。本稿是纸面候选。

以 $\mathcal F_U$ 表开面方片 $U$ 的全部真磁迹，$P_U$ 为条件期望。取 $K$ 为内部紧方片，$L=\operatorname{dist}_\infty(K,U^c)>0$。只在 $U$ 内测试，记
$$
             R_U(f)=(1-P_U)V(f),\qquad
             \mu=U^H,\quad \lambda=M^H,\quad H=A_1^0 .
$$
$\mu,\lambda$ 是[一阶响应稿 (1)–(3)](firstsign.md)的固定参考响应和能量，磁窗取高度 $h/2$ 对称的版本，$c_A=1$。

* $R_U$ 在 $U$ 内有**局部有限随机有号测度**版本，几乎必然 $|R_U|\ll\mu$，从而与面积及 $\lambda$ 都互奇异。特别对 $\phi_{h,x}(y)=h^{-2}\phi((y-x)/h)$，$\phi$ 为任意固定光滑紧支面概率窗，每一固定内部位置都有 $R_U(\phi_{h,x})\to0$ 依概率，对面积几乎处处的位置则几乎必然成立。即使在非固定场，这也与[局部误差 (2)][local]的一次范数严格正下盖并存。
* 存在正随机测度 $\mathcal B_U\ll\lambda$，可由同一份 $R_U$ 重建。记
$$
      c_\phi(h)=\frac{e_0(H,H)}
                      {E[\mu(\phi_{h,0})^2]}
                    \asymp (h g(h)^2)^{-1}.
$$
则对内片上任意确定有界 Borel 权 $f$，
$$
 \boxed{\quad \int f(x)c_\phi(h) R_U(\phi_{h,x})^2\,d^2x
                  \longrightarrow\mathcal B_U(f)
                      \quad\text{于 }L^1(\pi).\quad}               \tag{1}
$$
也可用正方片的均匀窗。极限与窗形无关。
* 记 $B(U;K)=E\mathcal B_U(K)$。在原有的场单位下，对 $K\Subset U\subset U'$，
$$
 \boxed{\begin{split}
 0\le B(U';K)&\le B(U;K)\le C |K|/L,\\
 B(U;K)-B(U';K)
    &=\lim_{h\downarrow0} c_\phi(h)
       \int_K E\big| (P_{U'}-P_U)V(\phi_{h,x})\big|^2\,d^2x .
 \end{split}}                                                      \tag{2}
$$
故不论片如何逐次扩大，各段都支付同一总量。若 $X$ 固定，所有这些量为零。若 $X$ 非固定，所有充分小方片上的每个正面积内片都有严格正的 $B(U;K)$。
* 第 5 节将 (2) 写成应力迹二点积分与一项非负条件投影的**有限差**，两项分别可以发散。固定 $U$ 后无需沿切线间的伸缩作平均。

## 2　同一内表下的两种响应

下面先在 $K\Subset U_0$ 固定条件环境；为留出卷积余量，$K$ 可先稍扩大。存在内表可测的两份正随机测度 $\mu_0,\lambda_0$，以及正的随机连续函数 $D$，使在 $K$ 上
$$
     \mu=D\mu_0,\qquad \lambda=D^2\lambda_0,\qquad
       E[D\mid\mathcal F_{U_0}]=1,\qquad C^{-1}\le D\le C.         \tag{3}
$$
$D$ 有确定的 Hölder 上盖，常数可依赖紧片和间距。这里 $\mu_0=P_{U_0}\mu$，一般 $\lambda_0$ 不是 $P_{U_0}\lambda$。

证明。独立抽取给定同一 $\mathcal F_{U_0}$ 的两份整面 $\xi,\xi'$。记 $w_h(y)=\Gamma_\xi(A_h^y,H)$，以撇号表另一份。则 $w'_h(y)/w_h(y)$ 在 $K$ 一致趋于一份正的 Hölder 比值 $R(\xi',\xi;y)$。给出所需一致性：设 $l$ 为 $h,k,|y-z|_\infty$ 的最大值，$l$ 足够小。在以 $y$ 为心半径 $r=16l$ 的内区，先把 $A_h^y,A_k^z$ 分别投到以自身为心、半宽 $4l$ 的侧顶壁，减去最小值再除以振幅。两份表下这些内读数和振幅精确相同。外参考高度取两片间距和 $H$ 最低高度中较小者的充分小固定倍。在[逐图样有号分解 (2)、(6)–(7)][ann]中，每个内读数的内因子可换成只读 $U_0$ 的量，误差 $O(l^\eta)$。内因子在两侧均有正下盖，因已除去真实振幅，正如[逐层稿第 2 节](instant.md)所用的分段。相同远端 $H$ 的外因子在此固定外几何下一致正且有界。于是每张表上两读数之比，除去共同的内振幅比后，在 $\xi,\xi'$ 间只差相对 $O(l^\eta)$。又 $w_h'/w_h$ 本身有固定正上下盖，因在固定内片半壁分段后内振幅相同，余下是固定倍率。这给
$$
      \left|w_h'(y)/w_h(y)-w_k'(z)/w_k(z)\right|\le C l^\eta .
$$
以上可先在格上比较，再由[片迹强收敛 (2)][patch]将同一内片的两份条件拷贝及整面预测联合传到极限，先固定正参数，使用可数稠密族和磁窗参数连续性。两个高度均可先限于二幂。

在[一阶响应稿 (1)](firstsign.md)和[随机测度 (1)][measure]的共同局部弱收敛列上传比值得 $\mu'=R\mu,\ \lambda'=R^2\lambda$。对第三份同内表拷贝，比值逐点相乘。故定义 $D(\xi;y)^{-1}=E[R(\xi',\xi;y)\mid\xi]$ 后，$D(\xi')/D(\xi)=R$，并有 (3)。内表可测性来自两独立条件拷贝相等。所有关于连续函数的条件期望均可先在可数点取值再按共同模延拓。

于是对任意随机有界连续系数 $a$，给定任一 $U\supset U_0$ 的预测可写为
$$
      (1-P_U)(a\mu)=w_U(a)\mu_0,\qquad
                w_U(a)=Da-P_U(Da).
$$
若 $a$ 有确定连续模，$w_U(a)$ 亦然。由[一阶响应稿 (3)](firstsign.md)，左边的空间平方在 (1) 的意义下趋于
$$
                         |w_U(a)|^2\lambda_0 .                     \tag{4}
$$
确实先将 $w_U(a)/D$ 在方片内用中心值代替，再用随机连续权积分，后一步按确定有限分片逼近即可。平方的上盖来自 $H$ 的正平方及其一致二次矩。光滑 $\phi$ 版本在该稿第 4–6 节将 $\fint_{Q_h}$ 换成对 $\phi_{h,x}$ 的平均，支撑只扩大固定倍。近邻积分仍用原上盖，二次下盖只取两块正质量互离子窗，内端分离仍按各根先除振幅再积分。故只改变 $c_\phi$，极限仍是同一测度。

## 3　外部误差的绝对值可和

按[体迹式 (1)][bulk]及[动参考单位][mov]，置
$$
  C_s(f)=-2s^2\int f(y)\left[\int k_{\Theta(z,s)}(y)\,d^2 z\right]\mu(dy),
  \qquad k_J=\frac{dU^J}{d\mu}.
$$
这里先对水平位置作环带截断，$s>0$；点应力用半径 $s/8$ 的有界壳代表。因 $c_A=1$，动参考的 $D_y J\,M_1(dy)$ 正好等于 $k_J(y)\mu(dy)$。记 $C_{s,r}$ 为其中 $|z-y|_\infty$ 在 $[r,2r)$ 的部分，$r=2^j s$，$j\ge0$，首档并入距小于 $s$ 的点。可改用光滑分割。每组有限尺度截断都属于第 2 节的 $a\mu$，$a$ 有确定局部有界及连续模。由[体迹式 (1)][bulk]，$f$ 支在 $U$ 内时
$$
               R_U(f)=\int_0^\infty
                   \sum_{j\ge0}(1-P_U) C_{s,2^j s}(f)\,\frac{ds}{s}.
                                                                    \tag{5}
$$
这里 $1-P_U$ 正好杀掉 $V$ 中和每个被积项中扣除的统一磁倍数。

记录同时控制两种范数的一步。写 $Z=(1-P_U)C_{s,r}$ 和 $m(h)=\sqrt h\,g(h)$，取 $1<p<3/2$ 为可用的严格壁臂幂。对 $x\in K$，$h$ 小于 $L$ 的充分小固定倍，有
$$
 \begin{aligned}
   E|Z(\phi_{h,x})|&\le C A(s,r,L)\,g(r),\\
   \|Z(\phi_{h,x})\|_2&\le C A(s,r,L)
       \begin{cases} m(h)/\sqrt r,& r\ge h,\\
                     g(r),& r<h,
       \end{cases}\\
   A(s,r,L)&=(s/r)^{p-1}\min(1,(r/L)^p).
 \end{aligned}                                                       \tag{6}
$$
这是[体迹稿 (4)–(5)][bulk]中保留挖孔余幂的两项估计。具体，在一次根高度 $\epsilon\ll s$ 时，投到半宽 $c r$ 的侧顶壁，振幅 $U_y\lesssim\Gamma_\xi(A_\epsilon^y,A_r^y)$。远处应力端的壳投到自身的互离半壁后减常数，余模至多 $C s^{-3}(s/r)^p$，首档直接用壳。乘 $s^2$ 及 $O(r^2)$ 面积后，保留的根积分为
$$
        C(s/r)^{p-1}\int |\phi_{h,x}(y)|\, r(g(\epsilon)/\epsilon)U_y\,d^2y .
$$
在 $r\ll L$ 时，将 $U$ 外填定，未改变近端函数，联合壁表的变化多付 $C(r/L)^p$。若 $r$ 与 $h$ 相比很小，分别在每个 $y$ 处作这一替换，所需半径 $L$ 的固定小倍仍可用。填定后所得量由 $U$ 资料决定，换成条件期望的误差在一次或二次范数中至多翻倍。根积分的一次矩由镜差至多 $C g(r)$，二次范数由[体迹稿 (5)][bulk]恰为 (6) 的两段上盖。先格上比较后取 $\epsilon\downarrow0$，即得估计。对一般有界窗取绝对值上盖亦然。

对 (6) 第一行在稍大的内片上积分，再用 $h\downarrow0$ 的卷积弱收敛及总变差下半连续，得到
$$
              E|Z|(K)\le C |K| A(s,r,L)g(r)
$$
（从外逼近方片）。对 $j$ 固定将 $s$ 换成 $r$，再求几何和。$p>\beta$、$\alpha>0$ 给
$$
                     E|R_U|(K)\le C |K| g(L).                     \tag{7}
$$
故 (5) 可作为局部有号测度逐样本绝对收敛，且各截断均对 $\mu$ 绝对连续，极限也如此。入射的 $\mu$ 与面积、$\lambda$ 两两奇异由[互奇异稿 (2)](crosssingular.md)。面积几乎处处的点态消失由测度微分定理。对固定位置 $x$，先取有限的 $s,r$ 紧段。其条件残差按 (3) 至多是常数乘 $\mu$，而 $\mu(\phi_{h,x})$ 几乎必然趋零。后一项可换为平移协变的动参考 $M_1$，在固定紧片上两者被确定常数双向控制。故由平稳性及面积微分在任一固定点成立。最后撤有限截断，用 (6) 首行的一致可和尾得到依概率消失。

## 4　从有号测度到二次预算

先取一列有限截断 $a_n\mu$ 趋向 (5) 中作 $1-P_U$ 以前的表达，意为 $1/n<s<n$、$0\le j\le n$，没有声称未投影的测度在总变差中有极限。对固定 $U_0$、$K\Subset U_0$，$w_{U_0}(a_n)$ 在
$$
            L^2(\pi(d\xi)\lambda_0(dy)|_K)
$$
中 Cauchy。确实由 (4) 其任意差的平方范数等于 (1) 中先取该截断差、再令 $h\downarrow0$ 的左侧期望。由 (6)，除以 $m(h)$ 后，$r\ge h$ 的档有可和上盖 $C A(s,r,L)r^{-1/2}$。$r<h$ 的全部档至多
$$
        C [m(h)]^{-1}\int_0^h g(r)(r/L)^p\frac{dr}r
                       \le C h^{-1/2}(h/L)^p\longrightarrow0.
$$
因此 Cauchy 性成立。记极限 $w$。$P_{U_0}w=0$，这里条件期望在上述乘积测度中对位置和 $\mathcal F_{U_0}$ 取，因 $\lambda_0$ 是内表可测，计算时只需按原来的 $\pi$ 补抽外表。

对 $U\supset U_0$，
$$
                   w_U(a_n)=(1-P_U) w_{U_0}(a_n).
$$
同一空间中的极限为 $(1-P_U)w$，因条件投影收缩。式 (4) 及上面的一致尾给
$$
        \boxed{\quad\mathcal B_U(dy)=|(1-P_U)w|^2\lambda_0(dy).\quad} \tag{8}
$$
严格说，取 (1) 的左右两端，先换成固定截断。右端误差由二次收敛和 Cauchy–Schwarz 控制。左端用同一不等式，加上刚才 (6) 的一致尾。固定截断的极限是 (4)，得到一次范数收敛。任意固定内部区域可另选 $U_0$，由 (1) 确认同一测度。$w$ 不由 $R_U$ 的普通 Radon–Nikodym 密度直接读取，因 $\mu$ 和 $\lambda$ 奇异，必须从上述空间分片或截断极限读出。

由 (8) 与正交投影得 (2) 的可加性，条件投影可换成任意介于 $\mathcal F_U$ 与 $\mathcal F_{U'}$ 的子资料，亦可换成自适应按顺序揭晓的资料。上盖由
$\int \min(1,(r/L)^p)r^{-1/2}dr/r\le C L^{-1/2}$ 得到。若 $U_j$ 递增耗尽平面，则 $B(U_j;K)\downarrow0$，故全部小步收益之和等于初始值。若 $X$ 尺度协变，$V=\Delta\xi$，以上全为零。否则由[局部误差 (2)][local]，对每个充分小的**固定** $s$，用半宽 $s$ 的方片以 $x$ 为心得
$$
      \liminf_{h\downarrow0}
       \|(1-P_{Q_s(x)})V(\phi_{h,x})\|_2/m(h)>0,
$$
这里 $Q_s(x)$ 临时按所引稿用半宽。由平移，正下盖与 $x$ 无关。取小到 $U\subset Q_s(x)$ 对全部 $x\in K$ 成立，减少所给资料只能增大误差。由 (1)、Fatou 及 $c_\phi(h)\asymp m(h)^{-2}$ 得所称严格正性。


## 5　应力谱与内表预测的有限差

取 $U_0=U$，写 $\mathfrak H=L^2(\pi(d\xi)\lambda_0(dy)|_K)$，$P_U$ 在此按第 4 节解释。置
$$
 A_t(\xi,y)=-2\int_t^\infty(s-t)
                    \int k_{\Theta(z,s)}(\xi,y)\,d^2z\,ds,\qquad
 b_X(r)=\langle\Theta(0)\Theta(r e_3)\rangle .
$$
这里积分以 $DA_t\in\mathfrak H$ 的意义取。由[共同梯度 (1)][rank]，$Dk_J$ 与 $Dk_G$ 在 $\mathfrak H$ 的内积为 $\int_K e_y(J,G)d^2y$。在 $e_y$ 所给的单点 Hilbert 空间中，用[二次法向势稿][pot]的
$\|v_y(\Theta(z,s))\|\le C s^{-9/2}(1+|z-y|/s)^{-3}$ 即得绝对可积，因为水平积分后是 $C s^{-5/2}$。在该空间中 $A_t$ 对应 $-2Q_t$，因此
$$
 \langle DA_t, DA_u\rangle_{\mathfrak H}
   =\frac{4\pi |K|}{3}\int_{t+u}^\infty (r-t-u)^3 r b_X(r)\,dr .    \tag{9}
$$
对 $0<t\le L$ 及任意 $0<\delta<p-1$ 有
$$
 \|(1-P_U)DA_t-w\|_{\mathfrak H}
         \le C_\delta\sqrt{|K|/L}\,(t/L)^\delta .                   \tag{10}
$$
事实上 $DA_t$ 比第 4 节截断在极限中多一个因子 $(1-t/s)_+$，先截再用 (4)、(6) 得各档投影残差的 $\mathfrak H$ 范数上盖 $C\sqrt{|K|} A(s,r,L)/\sqrt r$。将 $\min(1,t/s)$ 放大至 $(t/s)^\delta$，余和除去 $C\sqrt{|K|}$ 至多
$$
 t^\delta\sum_{j\ge0}2^{-j(p-1-\delta)}
    \int_0^\infty r^{-1/2-\delta}\min(1,(r/L)^p)\,\frac{dr}r .
$$
这证 (10)。因此
$$
 \boxed{\quad B(U;K)=
 \lim_{t\downarrow0}\left[
    \frac{4\pi |K|}3 \int_{2t}^\infty (r-2t)^3 r b_X(r)\,dr
          -\|P_U DA_t\|_{\mathfrak H}^2\right].\quad}               \tag{11}
$$
右边在正 $t$ 处的有限差与极限相差至多 $C_\delta |K| L^{-1}(t/L)^\delta$，即使两个正项各自可达 $|K|/t$。更一般地，对任意有限多个 $0<t_i\le L$，$\sum_i a_i=0$，用 (9) 算出的 $\|\sum_i a_i DA_{t_i}\|^2$ 与其内表投影平方范数之差非负且至多
$$
       C_\delta |K| L^{-1}\left[\sum_i |a_i|(t_i/L)^\delta\right]^2 .
$$
这是对任意一段零和组合的绝对误差，无需知道应力迹的实际下降阶。

## 6　伸缩时的损耗率

用以零为心、半宽 $s$ 的方片，定义
$$
 j_X^\pm(s)=\limsup_{h\downarrow0}\ \text{或}\ 
             \liminf_{h\downarrow0}\;
  c_\phi(h)\|(1-P_{Q_s(0)})V(\phi_{h,0})\|_2^2 ,
$$
上标 $+$ 取上极限，$-$ 取下极限。对 $0<l<s$，由 $Q_{s-l}(x)\subset Q_s(0)\subset Q_{s+l}(x)$ 在 $x\in Q_l(0)$ 上成立，平移协变和 (1) 给
$$
       j_X^+(s+l)\le B(Q_s(0);\overline{Q_l(0)})/|Q_l(0)|
                          \le j_X^-(s-l).
$$
所以除了至多可数的 $s$，上下极限一致。记两者共同的右连续化为 $j_X(s)$，由上式与 (1) 可知此函数与 $\phi$ 无关。它非增，满足 $0\le j_X(s)\le C/s$。若该轨道非固定，则在所有充分小 $s$ 严格为正。

取 $Y=X(a\,\cdot)/g_X(a)=\sigma_{\log a}X$，$a>0$，$F^{[a]}$ 为 $Y$ 中的读数拉回 $X$。由[共同梯度 (3)][rank]与[一阶响应 (1)](firstsign.md)，
$$
   M_X^{F^{[a]}}(a\,dy)=a^{-1}M_Y^F(dy),\qquad
   U_X^{F^{[a]}}(a\,dy)=a g_X(a)U_Y^F(dy).
$$
把 $F=H$ 代入，比较在 $X$ 中用 $ah$ 与在 $Y$ 中用 $h$ 计算的 (4) 未减条件期望版，得
$c_{X,\phi}(ah)a g_X(a)^2/c_{Y,\phi}(h)\to1$。这里可先在任意固定正面积内片积分取期望，两边极限按 $M$ 换元且严格为正。又[单腿速度 (1)][speed]给 $V_X(\phi_{ah,0})=g_X(a)V_Y(\phi_{h,0})$，条件资料直接换元。因此 $j_X(as)=a^{-1}j_Y(s)$，不需要任何尺度正则变化假设。

在实际切线空间取 $\mathfrak b(X)=j_X(1)$。已证
$$
   \boxed{\quad 0\le\mathfrak b\le C,\qquad
            u\longmapsto e^{-u}\mathfrak b(\sigma_u X)
                        \text{ 非增}.\quad}                         \tag{12}
$$
任一非固定场都有 $c_X>0$，使 $\mathfrak b(\sigma_{-u}X)\ge c_X e^{-u}$ 对一切充分大 $u$ 成立。故若每条实际轨道各有一列 $u\to\infty$ 满足 $\mathfrak b(\sigma_{-u}X)=o(e^{-u})$，便可接[局部误差稿所列的排慢漂移步骤][local]。目前 (12) 的指数损耗是来自 (9) 的一维逆长度，尚未找到去掉它的方法。定常正的 $\mathfrak b$ 在形式上仍通过该不等式。本稿没有由此外推无损的全轨道控制或 C。

[speed]: ../../20261211-scale-rigidity/traceprobe/velocity.md
[bulk]: ../../20261211-scale-rigidity/traceprobe/bulk.md
[local]: ../../20261211-scale-rigidity/traceprobe/local.md
[pot]: ../../20261211-ising-c4-05/energy/potential.md
[ann]: ../../20261211-ising-c4-03-even-channel/annealed.md
[patch]: ../../20261211-tangent-uniqueness/fk/subplane.md
[measure]: ../../20261211-ising-c4-05/energy/measure.md
[mov]: ../../20261211-ising-c4-03-even-channel/plane/chain.md
[rank]: ../../20261211-ising-c4-05/energy/rank.md
