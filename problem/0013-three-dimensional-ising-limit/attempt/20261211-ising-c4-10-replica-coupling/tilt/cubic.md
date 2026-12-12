# 弱正源的精确三次幂及可变代价

ising-10 内部 tilt，Lacia。采用[外部相对损失 (1)、(4)](exterior.md)的全部记号及候选前提，另用 09 端[三组以上的切分 (1)](../../20261211-ising-c4-09/cosine/join.md)。下文是连续体推导。结论旨在替代[径向导数 (1)](../../20261211-ising-c4-09/audit/power.md)中 $3+\kappa$ 对微小荷比的损失，**须另加一份可变代价**。没有得出原无代价命题把 $\kappa$ 取零的版本。上游未独立重审。

## 陈述

固定任一实际磁切线的任一正单位，$Q$ 为远端磁荷，$b_i(h)$ 为其一阶导数密度。球用最大范数。$h\ge0$ 为有界紧支体密度。取 $s\in2^{\mathbb Z}$，写
$$
        h_{i,s}=h\mathbf1_{B_s(i)},\qquad
        q_s(i;h)=g(s)Q(h_{i,s}),\qquad
        b_{i,s}(h)=b_i(h_{i,s}) .
$$
存在模型常数 $e_0>0$ 和连续非减函数 $0\le\eta\le1$，$\eta(0)=0,\ \eta(u)>0$ 对 $u>0$ 成立，可选在正半轴光滑且 $|u\eta'|+|u^2\eta''|\le C\eta$。置
$$
       B_i(h)=b_i(h)+\sum_s \eta(q_s(i;h))q_s(i;h)^2 b_{i,s}(h).
$$
则有
$$
 \boxed{\qquad
   \sup_{s>0,i}q_s(i;h)\le e_0
       \ \Longrightarrow
   Q(h)\le N(h):=\int h(i)B_i(h)^{1/3}di
          \le |h|^{2/3}\left(\int h(i)B_i(h)di\right)^{1/3}.
       \qquad}                                                     \tag{1}
$$
$\sup$ 中允许全部正半径。末项是 Hölder。代价中的 $b_{i,s}$ 始终是**同一球内重算**的梯度，不是全源梯度。对任一逐点更大的代价权，(1) 仍然成立。证明不要求三标近碰撞的连续模有指定幂次，也不要求小磁荷小组的线性化误差有指定速度。

思路是考察 $Q/N$ 在全部子源中的最大值。在一枚合适的小球和其补集间切一刀。两边的 $b$ 改变量对整表分配是二次的，和磁荷混合损失的三次项恰好有系数三之比。$1/3$ 次幂消去该项，余量用**同一切口上**的 $q^2\eta(q)$ 支付。极小荷都允许，故使用随 $q$ 任意慢降至零的权。

## 子源极大与选尺度

先对任意这样的连续非减 $\eta$ 工作，下文常数和小量均与 $\eta$ 无关。若 (1) 失败，可在 $0\le u\le h$ 中取使 $Q(u)/N(u)$ 最大的非零者，用 $h$ 重记。确实在固定有界密度和紧支撑下，用弱星紧性。$Q,b$ 在此拓扑下连续，$b$ 对紧集上观察点局部一致连续，见[源连续性 (2)、(6)](../../20261211-ising-kac-fold/filament/charge.md)。对固定 $s$ 和变化的 $i$，球截断因球面零体积同样成立。两端级数由 $C_h g(s)^2\min(s^6,1)$ 一致控制，故 $N$ 连续。质量趋零时 $Q/|u|,N/|u|$ 同趋一，由 $b_i(\lambda u)\to1$ 在支撑和 $\lambda\in[0,1]$ 上一致，以及同一尾界。极大值超过一就能取到。定义
$$
       k=Q(h)/N(h)>1,\qquad d\nu(i)=k h(i)B_i(h)^{1/3}di,
                  \qquad \mu=\mu_h .
$$
两测度总质量都是 $Q(h)$，任一子源 $u$ 满足 $Q(u)\le kN(u)$。不预设 $k$ 有上盖。

取[外部稿](exterior.md)的 $p$。$s^p g(s)Q(h\mathbf1_{B_s(x)})$ 在全部中心和半径上取到正的最大值，由紧性、滑动幂及两端上盖。记中心 $o$、半径 $r$，取
$$
 m=Q(h\mathbf1_{B_r(o)}),\qquad \theta=g(r)m,\qquad
       a_s=\theta(r/s)^p,\qquad m_s=a_s/g(s).
$$
于是 $Q(h\mathbf1_{B_s(x)})\le m_s$，且外部稿适用，$e$ 取固定小常数。后面将 $e_0$ 取至多为此常数。

## 变分密度在局部的上盖

若 $i$ 保留在子表 $u=h\mathbf1_T$ 中，距被删部分至少 $d>0$，置 $I=I_i(u,h-u)$。由外部稿 (1) 及 $\eta(q)q^2$ 非减，
$$
 \begin{aligned}
 B_i(u)-B_i(h)
  &\le b_i(h)(e^I-1)
       +\sum_{s\ge d}a_s^2\,[b_{i,s}(u)-b_{i,s}(h)]\\
  &\quad-\sum_{s\ge d}
     [\eta(q_s(i;h))q_s(i;h)^2-\eta(q_s(i;u))q_s(i;u)^2]\,
                                                    b_{i,s}(h).
 \end{aligned}                                                       \tag{2}
$$
第一行中的梯度差使用相同估计于被球再截的两表。并且对 $s\ge d$，
$$
        b_{i,s}(h)\le C (1+r/d)^{C e^2} b_i(h),\qquad
        \sum_{s\ge d}a_s^2\le C a_d^2 .
$$
因此第一行至多为 $C b_i(h)\theta^2(1+r/d)^{5p}$，取 $C e^2<p$。实际对任一 $R>0$ 把 $r,\theta$ 同时换成 $R,a_R$ 时，相同证明在 $R\ge r$ 仍给出 $C b_i(h)a_R^2(1+R/d)^{5p}$。因为此时从 $R$ 起的对数损失至多 $C a_R^2$，中间各层仍付 $C e^2$。若被删部分位于 $B_{4d}(i)$ 且 $d\ge r$，则第一行至多
$$
                  C b_i(h) a_d g(d)Q(h-u).                          \tag{3}
$$
这里只用 (1) 第二行及 $Q((h-u)_{i,s})\le Q(h-u)$。这些上盖均适用于 $\eta\equiv0$。按凹性，$\Phi_i(T)=B_i(u)^{1/3}/B_i(h)^{1/3}-1$ 至多为 (2) 右边除以 $3 B_i(h)$，故同样满足去掉 $b_i(h)$ 后的上盖。若需下盖，则被删前 $s<d$ 的项不动，所有梯度在删去后只增，故
$$
                 \Phi_i(T)\ge - C a_d^2(1+r/d)^{C e^2}.             \tag{4}
$$
事实上 $1-x^{1/3}\le 1-x$ 对 $0\le x\le1$ 成立。

有统一常数使
$$
                   \nu(B_R(x))\le C m_R\qquad (R\ge r).           \tag{5}
$$
设 $C_*=\sup_{x,R\ge r}\nu(B_R(x))/m_R$，固定这张表时有限。取 $S=B_L(x)$，$L$ 在 $[R,2R]$ 均匀。补表上的极大性及 $Q(h)-Q(h|_{S^c})\le\mu(S)$ 给
$$
            \nu(S)\le \mu(S)+\int_{S^c}\Phi_i(S^c)d\nu(i).
$$
$B_{8R}(x)$ 内用 (2)，任一 $i$ 到球面的距离小于 $uR$ 的概率至多 $2u$，$5p<1$，故此段的期望上盖 $C a_R^2 C_*m_R$。在距离 $d\asymp2^lR\ge 8R$ 的远环，用 (3)，其费用至多 $C a_d g(d)m_R C_*m_d=C a_d^2 C_*m_R$。几何求和并用 $\mu(S)\le C m_R$ 得 $C_*\le C+C\theta^2 C_*$，证得 (5)。

## 主尺度上两份分配相同

在坐标 $(i-o)/r$ 下把 $\nu,\mu$ 同除以 $m$，以下弱收敛只在固定紧集的连续测试上说。当 $\theta\downarrow0$，这两份测度的差弱趋零。具体地，对任意固定 $\delta>0$ 和固定倍 $r$ 内的任一中心，取 $S$ 半径在 $[\delta r,2\delta r]$ 均匀的球，则
$$
                      E|\nu(S)-\mu(S)|\le C_\delta\theta^2m .       \tag{6}
$$
常数可依靠中心的固定范围。上一节对补表的论证给正部上盖，这次近区质量用 (5) 在较大球内上盖，远区同样求和。负部用 $\mu(S)\le Q(h|_S)\le kN(h|_S)=\nu(S)+\int_S\Phi_i(S)d\nu$，对内区用 (2) 即可。将连续紧支测试与这些随机半径的归一球核卷积后先用 (6)，继而令 $\delta\downarrow0$，由 (5) 和 $\mu$ 自身的球上盖即得弱收敛。故两份测度在任一子列上可再取子列有共同的局部弱极限。此极限非零，因为
$$
                          \mu(B_{2r}(o))\ge (1-O(\theta^2))m .     \tag{7}
$$
确实在只取 $B_r(o)$ 与 $B_{2r}(o)$ 外部的两部分时，由外部稿 (1) 第一行，逐点积分内源的增量至少为 $(1-C\theta^2)m$，由单调性至多 $Q(h)-Q(h|_{B_{2r}(o)^c})\le\mu(B_{2r}(o))$。特别有 $\nu(B_{3r}(o))\ge m/2$，对充分小的 $\theta$ 一致。若 $H=h|_{B_{Rr}(o)}$、$R$ 固定，在任一严格较小的同心球中，$|\mu_H-\mu|$ 的总变差亦为 $O_R(\theta^2 m)$，常数可依与外壁的间距。把 (1) 第一行用于每个 $th$ 的梯度后在 $t$ 上积分即可。

## 选一刀及磁荷损失

固定小 $\delta_0>0$。由 $m_s/m\le C(s/r)^{\alpha-p}$ 于 $s\le r$，可令 $m_{2\delta_0 r}\le m/4$。用固定多个半径 $\delta_0r$ 的球覆盖 $B_r(o)$，按次可加性选一球使独算磁荷至少 $c_0 m$，其中 $c_0>0$ 固定。以所选球心为心，取半径在 $[\delta_0 r,2\delta_0r]$ 均匀的球 $S$。两侧在 $B_{4r}(o)$ 内都有至少 $c_0 m$ 的独算磁荷。这里及下文可减小 $c_0$。

记 $T_i$ 为 $i$ 所在的一侧，即 $S$ 或 $S^c$。令 $\chi(i,y,z)$ 表三点不全在同一侧。对 $H=h|_{B_{Rr}(o)}$，$R>10$ 固定，定义
$$
   \mathcal P_R=\frac16\iiint \chi(i,y,z)\rho(i,y,z)
                                  d\mu_H(i)d\mu_H(y)d\mu_H(z).
$$
$D=Q(h|_S)+Q(h|_{S^c})-Q(h)$，则
$$
                        E D\ \ge E\mathcal P_R-o_R(\theta^2m) .     \tag{8}
$$
期望均对这一刀。先按 GHS 将两侧限制到 $H$，损失只减。这里可用 09 端[有限切分稿](../../20261211-ising-c4-09/cosine/spill.md)的证明，仅需单表下盖。为避免该稿的折扣和及原格最小间距条件，列明所需步骤。

* 对三标直径 $s\le\epsilon r$，被切开概率至多 $C s/r$，归一核至多 $C g(s)^2$。固定一标，其余两标的球质量各至多 $C m_s$。按二幂直径求和，此段对 $E\mathcal P_R$ 的贡献至多 $C_R\epsilon^{1-2p}\theta^2 m$。
* 先去掉距切口 $\sigma r$ 的两侧薄带，再按边长 $\delta r$ 的独立均匀平移网格分胞，$\delta\ll\sigma$，去掉网格面两侧宽 $\tau\delta r$ 的带。所得两组损失仍是下盖。余下固定个数的小片互距至少 $c_{\tau,\delta,\sigma}r$。组间距至少 $2\sigma r$。对每片，独算分配减去 $\mu_H$ 在其上的限制是正测度，期望质量 $O_{R,\sigma,\delta,\tau}(\theta^2m)$，由 (1) 首行用于 $t H$ 后积分。具体地每个固定站到片边距离 $d$ 的下尾为 $O_{\delta,\sigma,\tau}(d/r)$，梯度之比减一至多 $C\theta^2(1+r/d)^{3p}$。各片独算总质量和亦有固定参数下的确定上盖 $C_{R,\delta}m$。
* 用[跨组 (1)](../../20261211-ising-c4-09/cosine/join.md)，所有小片的总荷为 $O_{R,\delta}(m)$，故三次项以外的余项为 $o_{R,\sigma,\delta,\tau}(\theta^2m)$。其中相对误差 $C(\delta/\sigma)^\gamma$ 另计，系数与胞数无关。该稿用有限个分离片的投影、实磁荷与二点核，按[外部稿末节](exterior.md#连续传递口径)逐表送连续极限即可。混合核至多 $C_\sigma g(r)^2$，把各片分配换为 $\mu_H$ 限制的期望费用为 $O_{R,\sigma,\delta,\tau}(\theta^4m)$。换后跨组项的大小至多 $C_{R,\sigma}\theta^2m$，不依赖 $\delta,\tau$。
* 直径大于 $\epsilon r$ 的三标若落入上述任一薄带，期望损失至多 $C_{R,\epsilon}(\sigma+\tau)\theta^2m$。先令 $\theta\downarrow0$，再依次送 $\tau,\delta,\sigma,\epsilon$ 到零，即得 (8)。

## 相对损失的积分

记 $I_i=I_i(h|_{T_i},h|_{T_i^c})$，$d_i$ 为到切口的距离。对固定 $L>10$、$R>4L$，在 $B_{Lr}(o)$ 上除去 $d_i<\zeta r$ 的带，其中 $0<\zeta<\delta_0/2$ 固定。对这些点先截到 $H$，再用[外部相对损失 (4)](exterior.md#保留混合三标的系数一)，得到
$$
         I_i\le R_i+C R^{-2p}\theta^2+o_{L,R,\zeta}(\theta^2),
            \qquad
         R_i=\frac12\iint\chi(i,y,z)\rho(i,y,z)d\mu_H(y)d\mu_H(z).
                                                                    \tag{9}
$$
截断只须把 $b_i(h)$ 与 $b_i(H)$ 之比上盖，分子随删去外场而增。远处截断费用由 (1) 第一行给出。

在上述区域，$R_i\le C_{R,\zeta}\theta^2$。按 (5)–(6) 及紧尺度的三标核连续性，在积分上有
$$
 E\int_{|i-o|\le Lr,\ d_i\ge\zeta r} R_i\,d\nu(i)
                      \le 3E\mathcal P_R+o_{L,R,\zeta}(\theta^2m).
                                                                    \tag{10}
$$
说明这种使用弱收敛的方式。以 $r$ 为单位，核除 $g(r)^2$，固定两种截断后只读直径至少 $\zeta$ 的三标，沿任意列可取子列使核在此紧集上一致收敛，由[三标碰撞延拓](../../20261211-ising-c4-09/cosine/stretch.md)及归一伸缩紧性。小球中心也可取收敛子列。$\mu_H/m$ 作为整张有限测度抽取极限，在 $B_{Lr}$ 内及稍大邻域中与 $\nu/m$ 极限一致。随机的切口与带边对这些极限测度几乎处处有零边界质量。对于 $L$ 的固定外壁，可在左侧用紧支于稍大球且至多为一的连续上盖代替球指标。其余区域因核非负可放大到全部 $B_{Rr}$。右边含近重合奇性时只需作下盖，或用 (8) 首步的期望小尾。固定参数下用一致上盖积分即得 (10)。系数三只因 $R_i$ 的 $1/2$ 与 $\mathcal P_R$ 的 $1/6$。

## 切口处的严格余量

在 $B_{3r}(o)$ 中，取 $s\in[16r,32r]$ 的任一二幂。则 $B_s(i)$ 包含 $B_{4r}(o)$ 及 $S$。对每侧，$Q(h_{i,s})-Q(h_{i,s}|_{T_i})\ge c_1 m$ **以高概率同时成立**。为证这一点，将 $h$ 限在 $B_{64r}(o)$。任一侧独算损失的总和减去限制后的总荷期望为 $O(\theta^2 m)$，由 (1) 第一行沿限制场的剂量积分及随机边界。对任一子球两份场的损失不超过这个总损失，由 GHS。两侧在球内的独算磁荷各至少 $c_0m$，故除去概率 $O(\theta^2)$ 的切口即可有上述下盖。记保留事件为 $G$。在 $G$ 上，(2) 末行因此至少扣去
$$
              c_2\eta(c_2\theta)\theta^2 b_i(h)
                      \quad (i\in B_{3r}(o)).                      \tag{11}
$$
同一事件上，每侧在 $B_{4r}(o)$ 中的 $\mu_H$ 质量也至少 $c_1 m$，必要时再除去概率 $O(\theta^2)$ 的切口。具体地先由 (7) 的证明得 $\mu(B_{2r}(o))\ge(1-O(\theta^2))m$，$\mu(S)\le m/4$。再由 (1) 第一行和随机边界，$E[Q(h|_S)-\mu(S)]\le C\theta^2m$，故 $\mu(S)\ge c_0m/2$ 除去上述例外。$\mu_H$ 在这些位置不小于 $\mu$。于是
$$
                  R_i\ge c_3\theta^2
                  \qquad(i\in B_{3r}(o),\ G) .                     \tag{12}
$$
在 (9) 的区域，(2) 第一行等于至多 $b_i(h)(I_i+O_\zeta(\theta^4))$。令 $\gamma_i=b_i(h)/B_i(h)\in[0,1]$。用 $3\Phi_i(T_i)\le(B_i(h|_{T_i})-B_i(h))/B_i(h)$，得
$$
 \begin{aligned}
   3\Phi_i(T_i)
      &\le R_i+C R^{-2p}\theta^2+o_{L,R,\zeta}(\theta^2)\\
      &\quad- c_4\eta(c_4\theta)\theta^2
                    \mathbf1_G\mathbf1_{B_{3r}(o)}(i).             \tag{13}
 \end{aligned}
$$
实际上原上盖的主项为 $\gamma_i R_i$，扣项也乘 $\gamma_i$。若 $\gamma_i\ge1/2$ 直接用 (11)。若 $\gamma_i<1/2$，只凭 (12) 也可扣去所需的量。$c_4$ 不依赖 $L,R,\zeta$，取 $\eta\le1$。

在 $B_{Lr}$ 的被删带，期望的 $\Phi_i$ 正部积分至多 $C_L\zeta^{1-5p}\theta^2 m$，由 (2)、(5)。在 $B_{Lr}$ 外用 (3) 和 (5) 分二幂环，至多 $C L^{-2p}\theta^2 m$。扣项的期望权至少 $m/4$，因为 $\nu(B_{3r})\ge m/2$，而此球内的切带平均质量为 $O(\zeta m)$。所以 (10)、(13)、(8) 给
$$
             E\int\Phi_i(T_i)d\nu(i)
               \le E D+\big[\omega(\theta)-c_5\eta(c_5\theta)\big]
                                                   \theta^2m,        \tag{14}
$$
其中 $\omega(\theta)\downarrow0$ 可与 $\eta$ 无关。具体按给定精度先取 $L$ 足够大，再取 $R$ 使 $C_L R^{-2p}$ 足够小，再选小 $\zeta$，最后取足够小 $\theta$。所有估计只使用了 $\eta$ 在 $[0,1]$ 内非减。于是对全部这样权和满足极大性、选尺度条件的表取余项正部的共同尾上确界即可。$c_5>0$ 是固定常数。

## 选择代价

极大性给 $D\le k(N(h|_S)+N(h|_{S^c})-N(h))=\int\Phi_i(T_i)d\nu(i)$，这和 (14) 在 $\omega(\theta)<c_5\eta(c_5\theta)$ 时矛盾。为选出一份固定的权，可设 $w(u)=\min(1,\sqrt{\omega(u/c_5)}+\min(u,1))$，将 $\omega$ 延为非减有界函数。以 $\sup_{v\ge u} (u/v) w(v)$ 代替 $w(u)$，仍非减、趋零且翻倍至多增一倍。在对数变量向右取支于 $[0,1]$ 的光滑非负概率卷积即得 $\eta$，保持上盖、单调及所需导数估计。再取小 $e_0>0$ 使上述严格关系在 $0<\theta\le e_0$ 全部成立。证毕。

本稿仅给弱源上的 (1)。在 09 端近极值问题使用时，要把 $B_i$ 放到可作保质量微替换的实际代价之内，并处理把全表限制到首次达到固定小强度的球。只排除该球向无穷细逃逸尚不足以排除任意细尾部的弱层积累。
