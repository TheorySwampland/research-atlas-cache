# 双迹给出的全自旋质量上盖

沿用[自旋带上盖 (1)](log.md)、[真实转角 (1)](turn.md)和[静止方向 (4)](corner.md)的不变概率及上游前提。$M$ 表内部质量，$S$ 表输出自旋。以下均在未以角窗磨光的内部空间。$\kappa=\Lambda^2$，$L_r=J_\ell[m^2/(m^2+r^2)]$ 按正长度带理解。

## 全部自旋

对 $R\ge1$ 及任意 $\epsilon>0$，
$$
   \boxed{\quad
       \left(\int_R^{2R}
                \|M^2(\kappa L_1)(M)\|^2\,\frac{dM}{R}
          \right)^{1/2}\le C_\epsilon(\log(2+R))^{2+\epsilon}.
       \quad}                                                       \tag{1}
$$
确实用[双迹零轴 (1)](trace.md)和伸缩
$(\kappa L_{1/R})(s)=R^2(\kappa L_1)(Rs)$，在固定 $1\le s\le2$ 上对 $u(0,1/R;s)$ 应用自旋带上盖。每个二幂带 $J\le |S|<2J$ 对 (1) 左端至多贡献 $C_\epsilon(\log(2+J))^{3/2+\epsilon}$，真实单应力项的自旋亦有界。在 $|S|\le R^D$ 合并二次和即得所需的对数幂。此处 $D>1$ 为固定大数。其余部分在 $R\le M\le2R$ 上必有 $|S|M/(1+M^2)>cR^{D-1}$，故由真实转角估计，该部分对左端平方至多贡献 $C R^3R^{-\gamma(D-1)}$。可取 $D>1+3/\gamma$。有界 $R$ 用 $\kappa L_1$ 的普通范数。

特别
$$
         \int_1^\infty
         \frac{M^3\|(\kappa L_1)(M)\|^2}{(\log(2+M))^{5+\epsilon}}
                         \,dM<\infty .                              \tag{2}
$$
先在 (1) 用小于 $\epsilon/2$ 的参数，再按二幂带求和。若 $0<r\le1$，则
$$
 \begin{split}
 \|\mathbf1_{M\le r} M^2\kappa L_r\|&\le C\sqrt r,\\
 \|\mathbf1_{s\le M\le 2s} M^2\kappa L_r\|
             &\le C_\epsilon\sqrt s(\log(2+s/r))^{2+\epsilon}
                                     \qquad(s\ge r).                \tag{3}
 \end{split}
$$
第一式仅用同一伸缩和普通范数。这里 $M^2\kappa L_r$ 在任一有界质量带可直接读取，未要求全质量平方可积。

## 真长度联络

用 [08 联络 (1)、(8)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md) 的角型 $A,C$，写 $T=iC$，$L_A=\sqrt{1+A}$，$c=\sqrt{\pi/2}\,d$。此处 $A$ 指联络稿中的非负自伴算子。记 $P_a=\mathbf1_{a\le L_A<2a}$，$a\ge1$。则
$$
 \boxed{\quad
    \|P_a T d\|\le C_\epsilon \sqrt a(\log(2+a))^{2+\epsilon},
       \qquad
    \|P_a d\|\le C_\epsilon a^{-3/2}(\log(2+a))^{2+\epsilon}.
       \quad}                                                      \tag{4}
$$
因此 $d\in\operatorname{Dom} A^{3/4-\eta}$ 对每个 $0<\eta<3/4$。带对数的临界陈述为
$$
          (\log(2+A))^{-5/2-\eta}(1+A)^{3/4}d\in\mathcal N
                                      \qquad(\eta>0).               \tag{5}
$$

先在 $1<\lambda=\Lambda<2$ 取实非负非零紧支光滑函数 $\chi$，$\phi(\lambda)=\chi(\lambda)v$，$v=P_a v,\ \|v\|=1$。由联络型，$\|\phi\|\le C,\ \|M\phi\|\le C a$。把质量分到 $M\le r$ 及其上二幂带，在 $s\le M\le 2s$ 用
$\|\mathbf1_{s\le M\le2s}\phi\|\le C\min(1,a/s)$。由 (3) 相加，
$$
     |\langle M\phi,M\kappa L_r\rangle|
                 \le C_\epsilon\sqrt a(\log(2+a/r))^{2+\epsilon}.
                                                                    \tag{6}
$$
配对用闭型意义，[真实转角 (2)](turn.md)已给 $M\kappa L_r$ 的存在。和式在 $s<a$ 有 $\sqrt{s/a}$ 衰减，在 $s>a$ 有 $\sqrt{a/s}$ 衰减，足以吸收额外的对数幂。

在任一正长度紧带上 $L_r+2Z=-J_\ell h_r$，$h_r=m\mapsto r^2/(m^2+r^2)$，$Z=c/\lambda$。特别右侧不但范数为 $O(\sqrt r)$，还在全质量型域，$M$ 范数为 $O(r^{3/2})$，直接用 $J_\ell$ 的质量交织。用长度乘子 $f(\lambda)$ 紧支，且在 $\operatorname{supp}\chi$ 邻域等于 $\lambda^2$，由局部性及[联络稿的乘子上盖](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)，
$$
       \left|\langle M\phi,M\kappa L_r\rangle+
                           2\langle M\phi,M(f Z)\rangle\right|
                                     \le C a\sqrt r .               \tag{7}
$$
局部替换可用在 $\operatorname{supp}\chi$ 及其稍大邻域分别等于一、在 $f\ne\lambda^2$ 处等于零的截断。异带间的质量型为零，由该稿长度双对易式给出，包括与零长度空间的分离。乘子上盖在全空间也可直接用 $f^2+g^2=K$ 的质量型等式，$g=(K-f^2)^{1/2}$。因此无需给 $\mathsf M^2$ 的局部算子域加乘子假设。

在上述带内 $fZ=\lambda c$，故由联络型
$$
      M^2(\lambda c)=\lambda^{-1}(2c-4Tc)
$$
按紧支测试成立。确实 $\mathcal T^{-1}(\lambda c)=e^{x/2}c$，代入 $p^2+2Cp+A$ 后用 $(A-9/4)c=-3Tc$。于是
$$
 \langle M\phi,M(f Z)\rangle
     =\left(\int\chi(\lambda)\,\frac{d\lambda}{\lambda}\right)
                                \langle v,2c-4Tc\rangle .
$$
在 (6)–(7) 中取 $r=a^{-1}$，对 $v$ 取上确界即得 (4) 第一式。用同一联络方程及大 $a$ 上 $A-9/4\asymp a^2$ 得第二式。由二幂带求和即得 (5)。

[08 角域判据 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/residue/angle.md)所需的是无对数损失的 $d\in\operatorname{Dom} A^{3/4}$。本页尚未得到该端点。即使 (4) 中去掉对数，要由逐带上盖得该域仍须带间平方求和或独立的有界平均论证。
