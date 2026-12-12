# 盘外单磁测试漏掉的跨质量配对

ising-02（t17d），Lacia。三维最近邻、单位耦合、精确临界、零场、无限体积自由态，固定任一实际磁切线 $X$，$K_X(1)=1$。采用[半圆轨道 (1)–(5)](../front/orbit.md)、[盘模谱尾 (2)](../glide/edgeweight.md)、t16w [单磁谱 (1)](../../20261211-conformal-locality/light/scalar.md)及各自候选输入。三篇 Git blob 为 ac3f78e9、c2e36b90、5064b929。本页始终区分真实增广盘与仅由类空盘外单磁波确定的比较实空间。后者给出的模能量上盖即使在共形固定点也与零严格隔开。

## 质量分箱

在单磁子空间取质量 $m$，时间轴点波为 $\Psi(z)$，$\Im z>0$，时间平移正相位。写
$$
 \begin{gathered}
   K(r)=K_X(r)=\frac{2\pi}{r}\int e^{-rm}d\rho_X(m),\qquad
   \phi=\Psi(i)/\sqrt{K(2)},\\
   dp_u(m)=\frac{e^{-2um}d\rho_X(m)}{\int e^{-2um}d\rho_X},
      \qquad b=\int m\,dp_1=-\frac{K'(2)}{K(2)}-\tfrac12,\\
   u_y=\operatorname{sech} y,\qquad
   k(y)=\frac{\cosh y}{\pi\sinh^2 y},\qquad
   l(y)=\frac12\log\frac{u_y K(2u_y)}{K(2)},\qquad
   \dot{\mathcal F}=b-\int k(y)l(y)\,dy .
 \end{gathered}
$$
末式正是半圆稿 (5)。对磁质量的有限 Borel 分割 $\mathcal P$，以 $P_j$ 表第 $j$ 箱的单磁投影，$p_u(j)$ 为该箱的上述概率。忽略零概率的箱。

令 $G$ 是全空间或单磁空间中的标准实子空间。记其模算子和模共轭为 $\Delta_G,\mathcal J_G$，$K_G=-\log\Delta_G/(2\pi)$，$k_G=\langle\phi,K_G\phi\rangle$。假定对所有 $f\in C_c^\infty((-1,1);\mathbb R)$ 有
$$
         P_j\Psi(f)\in G,\qquad
              \Psi(f)=\int f(t)\Psi(t)\,dt,\qquad j\in\mathcal P .
                                                                    \tag{1}
$$
则 $k_G$ 的负端有限，正端可为无穷，且
$$
 \boxed{\qquad
      k_G\ge\dot{\mathcal F}
          +\frac12\int_{\mathbb R} k(y)
                \sum_j p_1(j)\log\frac{p_1(j)}{p_{u_y}(j)}\,dy .
       \qquad}                                                      \tag{2}
$$
第二项是两份离散概率的相对熵加权积分。只取固定两箱 $m\le1$ 和 $m>1$，该项便有不依赖 $X$ 的严格正下界。若 (1) 对任意分箱成立，则有
$$
         \boxed{\qquad
                   k_G\ge (1-2/\pi)b \ge c>0 .
                \qquad}                                            \tag{3}
$$
这些不等式未假设质量投影保持整个 $G$，也没有把 $G$ 的模算子逐质量对角化。

## 盘外的比较实空间

在单磁空间中令 $E$ 为全部实紧支光滑单磁测试真空波的实闭张成，测试支在开区 $|\mathbf x|>1+|t|$。取 $G=E'$ 为关于虚部的辛正交补。则 (3) 成立。事实上两点的每个质量层都是标量 Klein–Gordon 正能量核，虚部由有限传播在类空处消失。因此实盘内测试可以乘任意实有界质量窗而仍在 $G$ 中。时间轴窗由空间近似单位给出，时间 Fourier 快降保证普通范数收敛。$E$ 及 $G$ 均为标准实空间。两者都包含一个非空开集的实磁窗，正能量给出各自复张成的稠密性。具体地，若有复正交向量，则其与点波的配对在正能管内全纯，边值在开集为零，沿开集内的平行类时小段用半平面唯一性可得全空间为零，再用单磁谱的循环性。两者互为辛正交补，故交各自的虚倍为零。

在全空间上令 $G_D$ 为真实增广开单位菱形的 Tomita 实空间。由局域性，真实 $G_D$ 到单磁空间的正交投影落在 $E'$。因此
$$
                   k^\circ(X)=k_{G_D}\le k_{E'} .
$$
为说明这个方向，对任意 $\lambda>0$ 用标准实空间 $G$ 的 Tomita 算子 $S_G$，有
$$
   \langle\phi,(1+\lambda\Delta_G)^{-1}\phi\rangle
       =\sup_{\xi,\eta\in G}
          \left(2\Re\langle\phi,\xi+i\eta\rangle
                -\|\xi+i\eta\|^2-\lambda\|\xi-i\eta\|^2\right).
$$
这是 $S_G(\xi+i\eta)=\xi-i\eta$ 的图上配方。将 $\xi,\eta$ 同时投到单磁空间只会提高目标值。用对数的预解积分或先截两端再取极限，得所写方向。真实 $k^\circ$ 在固定点为零，所以仅凭这份盘外线性检验不能使上盖趋零。

## 分箱轨道证明

由 (1) 求和，所有内区间时间轴真波属 $G$，故盘模谱尾稿 (2) 的负端证明原样适用。它只用这个实空间包含和单磁时间谱。若正端的一阶矩发散，(2) 已成立。余下设正端的一阶矩有限。

把 $K_j$ 定为 $K$ 的谱积分限制于第 $j$ 箱，置
$$
    b_j=-K_j'(2)/K_j(2)-1/2,\qquad
    l_j(y)=\tfrac12\log\frac{u_y K_j(2u_y)}{K_j(2)} .
$$
令 $O_j$ 是半圆轨道稿 (3)–(4) 以 $l_j$ 替代 $l$ 的无零函数。各 $l_j$ 非负、偶、增长至多线性、在零附近为 $O(y^2)$。这里不要求每箱的谱单独满足滑动幂，只需 $K_j(2)>0$、$K_j\le K$ 及上述 Laplace 表达。故 $|O_j|\ge1$，在 $y-i\pi/2$ 实正，且 $O_j(0)=1,\ -iO_j'(0)=\int k l_j$。令
$$
 \begin{gathered}
      t(z)=\tanh(z/2+i\pi/4),\qquad a(z)=(1-t(z)^2)/2,\\
      Z_{\mathcal P}(z)=\frac{\sqrt{a(z)}}{\sqrt{K(2)}}
                \sum_j O_j(z)^{-1} P_j\Psi(t(z)),
                        \qquad -\pi/2<\Im z\le0 .
 \end{gathered}                                                     \tag{4}
$$
实边每项的平方范数为 $p_1(j)$，故整波范数恒一，且 $Z_{\mathcal P}(0)=\phi$。下边 $t(y-i\pi/2)=\tanh(y/2)$，配实紧测试后每项属 $G$。分布边值可逐项按时间积分分部取得。靠近下边的共同范数上盖为 $C e^{C|\Re z|}|\Im z+\pi/2|^{-\beta}$，来自 $|O_j|\ge1$、分箱正交和磁上幂 $\beta<3/4$。

令 $P_L^G=\mathbf1_{\{|K_G|\le L\}}$。半圆轨道稿的反射证明可用于
$$
         e^{-izK_G}P_L^G Z_{\mathcal P}(z).
$$
在中线上配实窗的值被 $\mathcal J_G$ 固定，故经 $\mathcal J_G$ 反射到整条带，实边和反射边的范数至多一。增长上盖及条带最大值原理给内点同一上盖。将其与 $\phi$ 配对，取 $z=-iv,\ 0<v<\pi/2$，再令 $L\to\infty$ 得
$$
        \Re\langle e^{-vK_G}\phi,Z_{\mathcal P}(-iv)\rangle\le1
$$
对充分小的 $v>0$ 成立。负端指数尾和正端一阶矩允许取右导数。具体地，第一槽与 $\phi$ 的配对用谱积分微分，乘 $Z_{\mathcal P}(-iv)-\phi$ 的一项只需第一槽范数连续。故
$$
    k_G\ \ge\ -i\langle\phi,Z_{\mathcal P}'(0)\rangle
       = b-\sum_j p_1(j)\int k(y)l_j(y)\,dy .
$$
由 $l_j=l+\tfrac12\log(p_{u_y}(j)/p_1(j))$ 即证 (2)。

两箱情形，$p_1((0,1/2))$ 和 $p_1((2,\infty))$ 有共同正下界。确实归一 Laplace 谱连续依赖切线，每枚切线在任意低正质量段 $(0,r)$ 及任意高尾 $(R,\infty)$ 都有正质量，否则磁二点的长端下幂或短端的严格下增长失败。用紧性即得。对 $1\le y\le2$，$dp_{u_y}/dp_1$ 是统一有界归一因子乘 $e^{2(1-u_y)m}$。用上述两段积分和 $K(2u_y)$ 的统一上盖，两箱低端概率差有共同严格正下界，故 (2) 的差项也有。

最后将分箱逐次加细至生成全部质量 Borel 集。相对熵按条件 Jensen 单调趋于全质量相对熵。这里也可对 $dp_{u_y}/dp_1$ 的条件均值取负对数，用条件均值的几乎处处收敛。对固定 $y$，条件均值有共同正下界，故负对数的正部有共同上界。负部的一致可积性由 $\log^+ x=o(x)$ 及条件均值的一次范数为一给出。差项趋于
$$
       \int k(y)\left(l(y)-b(1-u_y)\right)dy .
$$
因 $\int k(y)(1-u_y)dy=\pi^{-1}\int(\cosh y+1)^{-1}dy=2/\pi$，得 (3)。

## 真实盘上的固定有限测试

存在 $c_1,c_2>0$ 和固定有限组 $f_1,\ldots,f_N\in C_c^\infty((-1,1);\mathbb R)$，使任一实际切线上有
$$
 \boxed{\quad
   k^\circ(X)-\dot{\mathcal F}(X)\le c_1
        \quad\Longrightarrow\quad
       \max_{j\le N}
       \operatorname{dist}_{\mathbb R}
         \left(\mathbf1_{\{m\le1\}}\Psi(f_j),\,G_D\right)\ge c_2 .
       \quad}                                                       \tag{5}
$$
距离按 Hilbert 空间的实化读取。它等于与 $G_D'$ 单位球配对的虚部的绝对值上确界，因为实正交补为 $iG_D'$。因未分箱的波在 $G_D$ 中，高箱的距离与低箱相同。特别在固定点，盘对易代数有不能由盘外单磁线性真波给出的读数。这个结论没有把对易代数等同于某份指定的盘外局域网。

取 $c_1$ 为两箱共同差下界的一半。若不存在所说有限表，穷尽一组按各内紧段光滑拓扑稠密的测试，得到实际切线列 $X_n$，差至多 $c_1$，两箱在每个固定测试上的距离均趋零。时间谱共同多项式上盖允许把这个结论扩大到每一组固定紧支上的光滑紧测试紧族，在该族上一致。两箱 $p_1(j)$ 的共同正下界使对应的 $O_j^{-1}$ 在中线的任一紧段有全部固定阶共同导数界。因此 (4) 中线的实窗配对离 $G_D$ 趋零。这里允许切线及两箱投影随 $n$ 改变，不要求在阈值一处没有原子。

为核对近似反射，固定 $L$。令 $W_n(z)=e^{-izK_{G_D}}P_L^{G_D} Z_{\mathcal P}(z)$，所用空间和波均取第 $n$ 枚。以上距离趋零给
$$
         W_n(y-i\pi/2)-\mathcal J_{G_D}W_n(y-i\pi/2)
                       \longrightarrow0
$$
按任一实紧支测试在向量范数成立。确实先用 $P_L^{G_D}$，再用有界的 $\Delta_{G_D}^{1/4}P_L^{G_D}$ 和中线实性。额外因子 $e^{-iyK_{G_D}}$ 与 $\mathcal J_{G_D}$ 对易，在谱截断后可按 $y$ 的幂级数一致逼近，并在任意固定阶测试范数中控制余项。分布阶数一致来自时间积分分部。

在整条带上半部取标量函数 $\langle\phi,W_n(z)\rangle$，下半部用 $\langle\phi,\mathcal J_{G_D}W_n(\bar z-i\pi)\rangle$。两半部共同的局部可积上盖及上述边值差给出每个分布弱极限在全带满足 $\bar\partial=0$，两开半带内按正规族取局部一致极限。边界范数至多一，且由 (4) 的热时紧段上盖、谱截断和两箱 $l_j$ 在有限实段的共同导数界，极限在实边及反射边的模仍至多一。中线上用小圆盘的一次积分估计保留至多指数增长。条带最大值原理说明固定 $0<v<\pi/2$ 有
$$
       \limsup_n \Re\langle\phi,W_n(-iv)\rangle\le1 .
$$
对充分小的固定 $v$，按盘模谱尾稿 (2) 可一致去掉 $L$。仍由该尾界和 (4) 在原点附近的共同二阶导数界，左边展开到一阶只损失 $O(v^2)$，与 $n$ 无关。因两箱的差至少 $2c_1$，所选列这一阶导数至少 $c_1$，矛盾。原点附近的共同导数界也可直接由 $l_j$ 在原点附近的正规全纯延拓和其余实边至多线性的上盖，在 Poisson 积分中分近远两段取得。证毕。
