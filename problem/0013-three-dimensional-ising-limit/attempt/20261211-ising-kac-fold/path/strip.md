# 固定倍窄带只读得到位置原子

固定一条实际磁切线，使用本端[两位置 (1)–(5)][boost]、05 [归一位置强极限 (1)][strong]及[变宽窗 (1)][vary]的候选输入。单位置的第一种证明不依赖高阶记录导数或[有序乘积](product.md)。

记 $A$ 为真实物理正能量，$D^*D=A$，$I=DA^{-1/2}$ 在真空取零，$B_\epsilon$ 按 [05 光向约定][limit]，$\tau=\sqrt2\epsilon$，$E_\epsilon=\tau B_\epsilon A B_\epsilon^*=b+\epsilon^2 a$。记 $J_\epsilon=I B_\epsilon^*$，在 $\mathcal H=\mathbf1_{\{b>0\}}L^2(\pi)$ 上为等距。真面位置写作 $(x,y)$，$x$ 是推进方向，$y$ 是横坐标。光向位置概率为 $\lambda$，含中心位置，$G_g=\int g(y)\lambda(dy)$，$H_g=bG_g$。$b$ 与所有 $G_g$ 在同一个交换谱中。对每个谱点写
$$
          \lambda_{\rm at}(dy)
              =\mathbf1_{\{\lambda(\{y\})>0\}}\lambda(dy).
$$
这是逐份剖面的原子部分，允许原子位置随谱点变动。

## 结论

每个 $\phi\in\mathcal H$、$L<\infty$ 和非负有界连续 $g$ 均满足
$$
 \boxed{\quad
      \limsup_{\epsilon\downarrow0}\ \sup_{r\in\mathbb R}
       \int_{\{|x-r|\le L\tau\}} g(y)|J_\epsilon\phi|^2\,d\mu
           \ \le\
          \left\langle\phi,\left(\int g\,d\lambda_{\rm at}\right)\phi\right\rangle .
 \quad}                                                            \tag{1}
$$
$\mu=\pi M$ 为真标记测度。设 $\psi\in\operatorname{Dom}\sqrt A$，取 $\phi=\sqrt b\,\psi$，左侧也可将 $J_\epsilon\phi$ 换为 $\sqrt\tau D B_\epsilon^*\psi$。若 $\phi$ 的剖面在一个横区上几乎必然无原子，则这一区内任意固定倍 $\tau$ 纵条的归一位置能量趋零。若对这一 $\phi$，$x/\tau$ 在能量测度下紧，则其剖面必须几乎必然纯原子。由[条件谱判据](conditional.md)，原子部分还可进一步缩小。

与此相容，05 [平方根宽度 (1)][critical] 已给出 $x/\sqrt\tau$ 在上述测度下趋零。若一份输入的剖面有弥散部分，则每个固定倍 $\tau$ 纵条外的质量下极限至少为该输入在弥散部分的谱平均。这里说的是所有子列上界，没有先假定 $x/\tau$ 有概率极限。

## 局部纵坐标的聚点

任取中心 $r_\epsilon$，记 $s=(x-r_\epsilon)/\tau$。按真标记位置乘法定义
$$
                  Q_\epsilon(F)=J_\epsilon^* F(s,y) J_\epsilon .
$$
这是正算子值概率测度。对任意所给子列，在 $C_c(\mathbb R^2)$ 的测试上再取弱算子聚点 $Q(F)$，其为正算子值测度，$Q(1)\le1$。可对可数稠密窗和可分空间取对角子列。由 [05 归一位置 (1)][strong]，在 $y$ 上
$$
 \boxed{\qquad
       Q(\mathbb R,dy)\le\lambda(dy)
 \qquad}                                                           \tag{2}
$$
按算子值测度序理解，先对非负紧支连续横窗截 $s$ 即得。若 $r_\epsilon$ 留在零的固定邻域外，$x$ 在原位置测度下趋零给 $Q=0$。以下只取 $r_\epsilon\to0$。沿任意序列取进一步子列总可如此处理。

用原面的纵向平移 $\tau l$。选取纵动量的号，使搬到推进表象后等于 $\exp(i l(b-\epsilon^2a))$；若原方向相反，将 $s$ 同时取反不影响 (1)。$I$ 交织平移，位置在参考磁窗改变时只是以对应密度作酉换元。故取极限后，$Q$ 对 $s$ 平移协变，
$$
            Q(K+l,V)=e^{i l b} Q(K,V) e^{-i l b}
                                                \quad(l\in\mathbb R).
                                                                    \tag{3}
$$
$K,V$ 为纵、横 Borel 集，符号取成使上式成立。确实原来的极限等式只用固定紧支窗和强收敛的两份平移，随后由测度唯一性延拓。

## 与横窗外的光向能量对易

若实 $F$ 光滑紧支，$g$ 实光滑紧支且其支撑与 $F$ 的横坐标投影有正距，则
$$
 \boxed{\qquad
                   [Q(F), H_g]=0
                           \quad\text{按谱投影交换}.
 \qquad}                                                           \tag{4}
$$
关键是这里读到 $bG_g$。不把 $b$ 从 (4) 中约掉。

取 $f(x,y)=\chi(x)g(y)$，$\chi$ 实光滑紧支，在零点附近为一。取 $\psi,\phi$ 在固定 $A$ 能带，$u=B_\epsilon^*\psi,\ v=B_\epsilon^*\phi$。第一位置权取 $p_\epsilon(x,y)=F(s,y)$。当 $\epsilon$ 小时，这些权支在一个跟 $f$ 的支撑互离的固定紧片 $U$ 上。令 $T_p=\tau B_\epsilon L_{p_\epsilon} B_\epsilon^*$，$T_f$ 用固定面权 $f$。由 [05 变宽窗 (1)][vary]，$T_p$ 在该输入能带上一致有界。确实 $l=1+\operatorname{Lip}p_\epsilon\le C_F/\tau$，搬回后的输入在 $A\le C/\tau$，用 $Q_{p_\epsilon}A$ 及该稿 (1) 的误差
$C_F l^\sigma(l+C/\tau)^{1-\sigma}$ 即可。权的上确界可先归一。

因此对任一 $\phi$ 如上，$T_p\phi$ 沿所取子列有弱向量极限。其与任意固定紧能带 $\eta$ 的配对为
$$
       \lim\langle\eta,T_p\phi\rangle
          =\lim\langle\sqrt{E_\epsilon}\eta,
                         Q_\epsilon(F)\sqrt{E_\epsilon}\phi\rangle
          =\langle\sqrt b\,\eta,Q(F)\sqrt b\,\phi\rangle .
$$
稠密性确定整个弱极限。右侧配对还适用于 $\eta\in\operatorname{Dom}\sqrt b$，按 $A$ 谱截断逼近即可。另一方面 $T_f\phi\to H_g\phi$ 强收敛，由[本端两位置 (1)][boost]。用其 (4) 对每个正 $\epsilon$ 的两枚光滑分离窗，得
$$
 \boxed{\quad
    \langle T_p\psi,T_f\phi\rangle
       = \tau^2 E_\pi\iint p_\epsilon(Y) f(Z)
              \overline{c_u(Y,Z)}\, c_v(Y,Z)\,M(dY)M(dZ)
                              +O_{F,f,\psi,\phi}(\tau^{1-\rho}) .
 \quad}                                                            \tag{5}
$$
这里 $\rho=3-2p\in(0,1)$ 用[能带上盖 (2)][weight]的指数。确实 (4) 中的 $k$ 项不微分 $p_\epsilon$，直接以其上确界和固定紧支估计。取一枚固定截断，在 $U$ 上为一，在 $f$ 支撑上为零。该项由两输入各自对截断的 $J$ 上盖及 Cauchy 控制，乘 $\tau^2$ 后至多 $C\tau^2(1/\tau)^{1+\rho}$。

(5) 右侧主项为 Hermitian 型。左侧用一弱一强，得到
$$
             \langle b^{1/2}\psi,Q(F)H_g b^{1/2}\phi\rangle
$$
仍为 Hermitian 型。$\bigcup_{R\ge1}\mathbf1_{\{A\le R,\ b\ge1/R\}}\mathcal H$ 在 $H_g$ 的算子图中稠密，并含在所用 $b^{1/2}\phi$ 中。图稠密可先截 $b$ 到正紧段，此时 $|H_g|\le\|g\|_\infty b$ 有界，随后再截 $A$。$Q(F)$ 有界自伴，于是保持 $H_g$ 的域且与它对易，给 (4)。

另一条证明允许 $p_\epsilon$ 只给支撑及上确界，不用它的 Lipschitz 常数。把 (5) 左边改成 $\tau^2\langle Du,p_\epsilon D L_f v\rangle$，按[互离根 (3)](tensor.md)及[分离上盖 (2)](power.md)误差是 $O(\tau^{1-\rho-\nu})$，$0<\nu<1-\rho$。由[有序乘积 (1)](product.md)得 $E_\epsilon^{1/2}T_f\phi\to b^{1/2}H_g\phi$，直接传极限即可。[多位置稿 (2)](multiple.md)采用这一版本。

特别对任意开区间 $V$、$V'\subset V$ 的 Borel 子集，$Q(K,V')$ 与 $H_{\mathbf1_{\mathbb R\setminus V}}$ 强交换。先在 $V$ 内用紧支窗，以测度逼近 $Q(K,V')$。对外面的光向能量，先用支在闭区间外且留间隙的光滑权，再取预解算子或指数的强极限。固定端点在算子值的 $\lambda$ 下无质量，因中心位置为 Lebesgue 直积分变量，见 [05 窄带投影 (3) 后][null]。同理可在外侧另乘任意有界 Borel 横窗。

## 在带标记的光向空间分出一份原子

把 $\mathcal H$ 按 $(b,\lambda)$ 作共同谱表示，重数保留，谱参数写 $\omega$，控制测度 $d\sigma(\omega)$。定义
$$
           \mathcal K=\int^\oplus
                 \mathcal H_\omega\,d\sigma(\omega)\,\lambda_\omega(dy).
$$
$\mathcal H$ 以常于 $y$ 的截面等距嵌入，记嵌入为 $\iota$。在简单和上由
$$
  \langle p\otimes\psi,\ \widetilde Q(K)(q\otimes\phi)\rangle
          =\int\overline{p(y)}q(y)\,d\langle\psi,Q(K,dy)\phi\rangle
                                                                    \tag{6}
$$
得到 $\mathcal K$ 上正算子值测度，$\widetilde Q(\mathbb R)\le1$。确实对有限个位置权先取同一分割上的阶梯函数，由 (2) 逐片有 $0\le Q(K,V)\le\lambda(V)$，故整个平方夹在零与 $\mathcal K$ 范数平方之间。简单和稠密，弱可数可加性由标量测度和一致上盖得到。该测度与 $y$ 乘法强交换。

用二幂半开区间 $V_n(y)$ 包含 $y$，长度 $2^{-n}$。端点的可数例外可忽略。由 (4) 后的延拓，$\widetilde Q(K)$ 与下式强交换，
$$
            b\int_{z\notin V_n(y)} g(z)\lambda(dz),
$$
其中 $g$ 为任意实有界 Borel 窗。具体在每个 $y$ 片内用 (6)，对两槽分别乘上述算子的同一指数，右侧由外侧交换不变。合并全部 $y$ 片即可。令 $n\to\infty$，指数由共同谱支配收敛。于是 $\widetilde Q(K)$ 与整份外部能量测度
$$
       \rho_y(dz)=b\mathbf1_{\{z\ne y\}}\lambda(dz)
$$
的有界读数都强交换。这里的 $\rho_y$ 与 (5) 的常数指数 $\rho$ 无关。特别与 $b-b_y$ 强交换，其中
$$
                         b_y=b\,\lambda(\{y\}) .
$$
(3) 在 (6) 上仍成立，故可以消去外部能量，
$$
 \boxed{\qquad
       \widetilde Q(K+l)= e^{i l b_y}\widetilde Q(K)e^{-i l b_y}.
 \qquad}                                                            \tag{7}
$$
对 $\mathbf1_{\{b_y=0\}}\mathcal K$ 内向量，$\widetilde Q$ 的对角测度为有限的平移不变正测度，必为零。再由正性，
$$
                   \widetilde Q(\mathbb R)\le\mathbf1_{\{b_y>0\}} .
                                                                    \tag{8}
$$
压回 $\iota\mathcal H$ 即 $Q(\mathbb R,dy)\le\lambda_{\rm at}(dy)$。这一步允许一份概率同时含原子和弥散两部分。

## 回到固定倍的纵条

在任意选定中心序列上用覆盖 $[-L,L]$ 的紧支连续纵窗上盖，取值不超过一。横端先用紧支连续非负 $g$。按局部弱聚点和 (8)，上极限由 (1) 右侧控制。一般有界连续 $g$ 用未限纵条的整份横测度紧性撤去截断。中心序列可沿上极限选取，故有 (1) 的上确界。因 $\sqrt\tau D B_\epsilon^*\psi=J_\epsilon\sqrt{E_\epsilon}\psi$ 且 $\sqrt{E_\epsilon}\psi\to\sqrt b\,\psi$，能量版亦证得。

令 $L\to\infty$ 后 (1) 的右侧不变。因而 $x/\tau$ 在任意移心下若有紧性，则取 $g=1$ 必有 $\lambda_{\rm at}(\mathbb R)=1$ 在所用输入的谱上几乎处处。这里未由全位置能量反推紧性。

[boost]: ../mirror/boost.md
[weight]: ../mirror/weight.md
[vary]: ../../20261211-ising-c4-05/action/vary.md
[strong]: ../../20261211-ising-c4-05/boost/strong.md
[limit]: ../../20261211-ising-c4-05/boost/limit.md
[critical]: ../../20261211-ising-c4-05/evolution/critical.md
[null]: ../../20261211-ising-c4-05/evolution/null.md
