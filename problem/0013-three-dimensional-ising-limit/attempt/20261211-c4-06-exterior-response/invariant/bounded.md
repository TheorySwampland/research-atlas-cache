# 二原子角谱没有有界的约化片

Lacia，ising-06，v1，2026-12-12 UTC。采用 08 [二重排除](../../20261211-ising-c4-08-even-spectrum/crest/rank.md)（242692fb）、[质量矩](../../20261211-ising-c4-08-even-spectrum/crest/euler.md)（16c5901e）、[二原子](../../20261211-ising-c4-08-even-spectrum/crest/binary.md)（f174be63）与[调和转移](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md)（a0e15ffb）所列的候选输入。另用 07 [读数幂 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)（d58b13f0）及[有限支撑层的密度 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/density.md)（f25d762f）。本页把 08 质量矩稿的标量乘积式加强到向量乘积式。只在动力学已经保持的角片上搬动质量幂，不要求 $\operatorname{Dom}J$ 由位置乘子保持。

## 结论

取伸缩不变概率和增广网。仍取 08 的全局图条件 $T=iC:\mathcal V_A\to\mathcal N$ 有界，$\mathcal V_A=\operatorname{Dom}\sqrt{1+A}$。设 $d\ne0$，归一 $\|d\|=1$，且在 $d$ 的共同谱下几乎处处为二原子。正长度表示为 $L^2(d\lambda;\mathcal N)$，正位置的权为 $w=\sin^2(\theta/2)$，$\theta\in(0,\pi)$，$d\sigma_d$ 是 $d$ 的角测度。则
$$
 \boxed{\quad
    \text{若 }A,T\text{ 在二原子角谱集 }\Omega\text{ 上保持其角空间且有界，}
                     \qquad\sigma_d(\Omega)=0 .
       \quad}                                                       \tag{1}
$$
准确说，$\mathcal N_\Omega$ 是全角空间中限制到该二原子角谱集的子空间，包含其余内部重数。假设 $\mathcal N_\Omega\subset\operatorname{Dom}A$，且 $A,T$ 在其上取值于 $\mathcal N_\Omega$ 并有固定范数上盖。不假设这个空间有限维，也不假设它给出的半轴子空间约化完整自伴质量。$\Omega$ 可为无内点的可测集。可数多份不同上盖的片仍只能覆盖零测集。

证明中真正使用全局图条件的地方是 08 的普通二次向量转动式。若另有该式和下述弱链式，也可直接采用这些前件。未证明全局图条件或局部有界性是实际模型的必然性质。

## 局部公式

令 $H=M^2$，$J=MS$，$M$ 为物理质量，$S$ 为带号静止自旋。记 $\mathcal V=\operatorname{Dom}(1+H)^{1/2}$，$\mathcal D=\mathcal V\cap\operatorname{Dom}((1+H)^{-1/2}J)$。在 $\mathcal D$ 上 $J$ 可按 $\mathcal V^*$ 取值。取 $I\Subset(0,\pi)$，使 $d\sigma_d$ 在其上有严格正的解析密度。按[二原子稿](binary.md#结论)，可数多份这种开段已覆盖 $d$ 的满测集。将 $\Omega$ 缩到 $I$ 内，仍用同一记号。由[质量矩稿](../../20261211-ising-c4-08-even-spectrum/crest/euler.md#任意质量矩的标量式)，$A,T$ 在该片上与角乘子对易。它们可视为有界算子场，在局部公式里也可直接用整个 $\mathcal N_\Omega$ 上的有界算子。

取真长度开段 $O\Subset(0,\infty)$，下列坐标的光滑延拓均留稍大的盒。在二原子层上 $\lambda,\theta$ 可由有限个离零位置剖面读数光滑恢复，见[振荡稿 (2)–(4)](angular.md#质量与转动的压缩)。取 $\Theta$ 为一个实的有界光滑读数乘子，在稍大盒内恰为 $\theta$。对于 $f\in C_c^\infty(O)$、$h\in C_c^\infty(I)$，有普通二次向量式
$$
  \begin{aligned}
       v_h&=f h d,\qquad
       Jv_h=hY_f+h' W_f,\qquad
       J(\Theta v_h)=\Theta Jv_h+h W_f,\\
       W_f&= f'd+\frac f\lambda B_1,\qquad
                   B_1=d+u,\qquad u=u_\psi,\quad \psi'=1\text{ 于 }I .
  \end{aligned}                                                       \tag{2}
$$
$u_\psi$ 用 08 [调和转移 (1)](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md#结论)的规范。式 (2) 见 08 [调制式 (5)](../../20261211-ising-c4-08-even-spectrum/crest/rank.md#角调制)。具体取稍大角窗在 $I$ 上恒一，把这枚输入的 $J$ 像在本片的值作为 $Y_f$。转动的双对易子在二原子坐标上为
$$
                       \mathcal B(F,G)=-F_\lambda G_\theta-F_\theta G_\lambda .
                                                                    \tag{3}
$$
故乘 $h$ 时无二阶角导数，交叉项和 $J(\psi Z)$ 一起给 (2)。各项只见本片内的二原子角谱和 $\lambda\in\operatorname{supp} f$，较大的辅助窗在 (2) 中由 $h,h'$ 去掉。严格地说 $Y_f,W_f$ 可都取在 $O\times I$ 上限制后的值。普通向量的 $\theta$ 谱在这个层上对 $d\theta$ 绝对连续。由 07 [有限支撑层 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/density.md#结论)取两个原子，已得任一有限控制权下 $w$ 的密度，读 $\theta$ 即可。角向量可先乘一枚非零的紧支径向函数得到同一断言。

在 $\mathcal N_\Omega$ 上，$T$ 斜自伴，紧支光滑径向向量的质量平方为
$$
       H=-\partial_\lambda^2-\frac{2T}{\lambda}\partial_\lambda+
                 \frac{V}{\lambda^2},\qquad V=A-\tfrac14+T .
                                                                    \tag{4}
$$
这是[紧段算子识别](../../20261211-ising-c4-08-even-spectrum/ward/trace.md#正长度上的微分与约化)。每次作用后仍是同片的光滑紧支向量，因此 (4) 可在任意有限阶重复。

## 短时间的质量波

设 $\rho(m)=\int\varphi(s)\cos(sm)ds$，$\varphi$ 为实偶光滑紧支函数，支在零附近足够小的固定区间。对任意 $v\in L^2(O;\mathcal N_\Omega)$ 有
$$
      \rho(M)v\in L^2(\widetilde O;\mathcal N_\Omega),\qquad
                   \Theta\rho(M)v=\rho(M)\Theta v ,                \tag{5}
$$
其中 $\widetilde O$ 为恢复坐标留出余量的稍大正长度段。特别 $[\Theta,\rho(M)]z$ 在 $O\times\Omega$ 上投影为零，对任意普通 $z$ 均成立。

验证 (5)。先取紧支光滑的 $\mathcal N_\Omega$ 值输入。令 $v(\lambda)=e^{-T\log\lambda}y(\lambda)$，则 (4) 变为 $-\partial_\lambda^2$ 加上势
$$
       \lambda^{-2}e^{T\log\lambda}(A-1/4+T^2)e^{-T\log\lambda}.
$$
在 $\widetilde O$ 上光滑有界，延为全实线上的紧支光滑有界势，保持与 $\theta$ 乘子对易。以零初速度解波方程。用自由波的区间积分公式逐次代入势项，在任一固定短时间内由有界势和时间积分的阶乘分母收敛，解支撑至多两边各扩大 $|s|$。空间导数可逐阶微分同一方程，故紧支光滑性保持。支撑尚在 $\widetilde O$ 时，乘回 $e^{-T\log\lambda}$ 就给完整 $H$ 的强波方程，由自伴性和相同初值等于 $\cos(sM)v$。整个构造与角乘子对易。积分后再用普通范数逼近得到 (5)。此处完全未查看零长度处的自伴延拓。

## 获得可测角片上的对易式

用 $\mathcal T_0$ 表 07 原测试族再乘任意有限光滑读数乘子所得向量的线性张成。它普通稠密，且对所用乘子稳定。由 07 [幂稿 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#结论)，$\mathcal T_0\subset\mathcal D$。对 $v\in\mathcal V$ 只按这族测试定义
$$
     \langle z,\mathfrak D v\rangle
        =\langle Jz,\Theta v\rangle-\langle J\Theta z,v\rangle
                         \quad(z\in\mathcal T_0).
$$
内积右线性。对每个固定 $z$，这是 $\mathcal V$ 上的连续泛函。对实读数乘子 $F$，幂稿链式直接给
$$
       \langle z,\mathfrak D(Fv)\rangle
          =\langle Fz,\mathfrak D v\rangle-\langle z,\mathcal B(F,\Theta)v\rangle .
                                                                    \tag{6}
$$
事实上 $J(F\Theta z)=FJ(\Theta z)+\Theta J(Fz)-F\Theta Jz-\mathcal B(F,\Theta)z$。代入展开即可。特别若 $v$ 支在 $O\times\Omega$ 的二原子层，$F$ 在此恢复光滑实函数 $F(\lambda)$，则最后一项为 $+\langle z,F'v\rangle$。不须把 $J Fv$ 定义为单独的图向量。

写 $d_\Omega=\mathbf1_\Omega d$，$B_\Omega=\mathbf1_\Omega B_1$，$W_{f,\Omega}=f'd_\Omega+f B_\Omega/\lambda$。主张对每个整数 $k\ge0$，
$$
        \boxed{\qquad
            \mathfrak D H^k(f d_\Omega)= H^k W_{f,\Omega}
                            \quad\text{在 }\mathcal T_0\text{ 上}.
              \qquad}                                                \tag{7}
$$
先证光滑短时质量窗的同一式。仍取光滑实 $h$，在 (2) 用 $J$ 与 $\rho(M)$ 强对易和自伴性，有
$$
 \begin{aligned}
  &\langle Jz,\rho(M)\Theta v_h\rangle-
                              \langle J\Theta z,\rho(M)v_h\rangle\\
  &\qquad=\langle\rho(M)z,hW_f\rangle
       +\langle [\Theta,\rho(M)]z,hY_f\rangle
       +\langle [\Theta,\rho(M)]z,h'W_f\rangle .                     \tag{8}
 \end{aligned}
$$
$\rho$ 迅降，所以可在左边使用 $\mathcal V^*,\mathcal V$ 配对，也可把 $J$ 移到右侧的普通图向量上。此处 $\Theta$ 留在指定次序，尚未在整个空间与 $\rho$ 对换。

最后一项写为 $\int h'(\theta)g(\theta)d\theta$，其中 $g$ 是 $[\Theta,\rho(M)]z$ 与 $W_f$ 的角谱交叉密度，局部一次可积。由 (5) 有 $g=0$ 于 $\Omega$ 几乎处处。(8) 其余各项全是对 $h$ 的积分，且有局部一次可积的角密度。左边可用 $\rho(M)Jz,\rho(M)J\Theta z$ 两个普通向量验证，右边用 (2) 后的角谱密度。因此 $g\in W^{1,1}_{\rm loc}(I)$，$g'=0$ 于 $\Omega$ 几乎处处。最后一句可取绝对连续版本，在零集的密度点和导数存在点直接取差商。于是将 (8) 的最后一项分部后，所有项均可取 $h=\mathbf1_\Omega$，最后一项及 $Y_f$ 项同为零。此处取 $I$ 内相对紧的 $\Omega$ 即足够，用可数穷尽处理一般情形。由 (5) 现在可以在左边第一项中对换 $\Theta,\rho(M)$，得
$$
              \mathfrak D \rho(M)(f d_\Omega)=\rho(M)W_{f,\Omega}.
$$
取 $\rho(m)=m^{2k}\phi(\epsilon m)$，$\phi$ 是同类窗且 $\phi(0)=1$，其时窗仍在所需小段内。由 (4)，两份输入均在 $H$ 的全部幂的域。于是左边的输入在 $\mathcal V$、右边在普通范数收敛，得到 (7)。

## 向量乘积极限

以下仅在 $\mathcal N_\Omega$ 中写角算子。对 $s<0$ 定义
$$
   H_s=-s(s-1)-2sT+V,\qquad Q_s=\frac{H_s}{-s(s-1)},\qquad
   P_k(s)=Q_{s-2k+2}\cdots Q_{s-2}Q_s,\qquad
      c_k(s)=(-1)^k\prod_{j=0}^{2k-1}(s-j).
$$
在开段中，$H^k(\lambda^s a)=c_k(s)\lambda^{s-2k}P_k(s)a$。选固定非零实窗 $\xi\in C_c^\infty(O)$，在 (7) 取 $f$ 在 $\operatorname{supp}\xi$ 的邻域等于 $\lambda^s$，在 $O$ 内光滑截断。用 (6) 乘上在此段实现 $\xi(\lambda)\lambda^{-s+2k}/c_k(s)$ 的乘子。由 $c_k(s-1)/c_k(s)=(s-2k)/s$，得到
$$
 \begin{aligned}
    \mathfrak D\big(\xi P_k(s)d_\Omega\big)
      &=\xi'P_k(s)d_\Omega+\frac{\xi}{\lambda}
         \left[(s-2k)(P_k(s-1)-P_k(s))d_\Omega
                 +\frac{s-2k}{s}P_k(s-1)B_\Omega\right] .
 \end{aligned}                                                       \tag{9}
$$
左边测试始终是任意固定 $z\in\mathcal T_0$。这个等式保留 $B_\Omega$ 的全部重数方向。

任取 $r>0$，令 $\kappa_0=2/(e^r-1)$，$s=-\kappa_0 k$。有算子范数极限
$$
 \begin{aligned}
      P_k(s),P_k(s-1)&\longrightarrow e^{-rT},\\
          (s-2k)(P_k(s-1)-P_k(s))
                              &\longrightarrow (1-e^r)Te^{-rT}.
 \end{aligned}                                                       \tag{10}
$$
核验第二行的精度。在 $s-1\le y\le s$ 内，
$$
    Q_{y-2j}=1+\frac{2T}{y-2j-1}
                     -\frac{V}{(y-2j)(y-2j-1)} .
$$
逐项近似为 $\exp(2T/(y-2j-1))$，范数误差 $O(k^{-2})$，对 $y$ 求导误差 $O(k^{-3})$。常数可依赖 $r$。各部分积一致有界，导数为 $O(k^{-1})$。故望远镜求和给乘积误差 $O(k^{-1})$、导数误差 $O(k^{-2})$。指数和中标量系数为积分 $\int_0^k 2/(y-2t)dt$ 的中点和，等于 $-\log((y-2k)/y)+O(k^{-2})$，对 $y$ 的导数误差 $O(k^{-3})$。因此
$$
     \partial_y P_k(y)=
       -\left(\frac1{y-2k}-\frac1y\right)Te^{-rT}+O(k^{-2}) .
$$
从 $s$ 积到 $s-1$ 再乘 $s-2k$ 即得 (10)。

置 $b_\Omega=B_\Omega-Td_\Omega$。(4) 给 $\|\xi a\|_{\mathcal V}\le C_\xi\|a\|$，故在 (9) 的左边可用 (10) 的普通范数极限。得到
$$
   \boxed{\quad
     \mathfrak D(\xi e^{-rT}d_\Omega)
       =\xi'e^{-rT}d_\Omega+\frac{\xi}{\lambda}
            \big(Te^{-rT}d_\Omega+e^r e^{-rT}b_\Omega\big) .
          \quad}                                                     \tag{11}
$$
$\mathfrak D$ 只在固定测试上连续已经足够。$T$ 斜自伴，故左边对任意固定 $z\in\mathcal T_0$ 的配对在全部 $r>0$ 一致有界。右边除末项外也是如此。

## 片上不可能的余项

于是对每个 $z\in\mathcal T_0$ 有
$$
      |\langle z,(\xi/\lambda)e^{-rT}b_\Omega\rangle|
                         \le C_z e^{-r}\qquad(r>0).
$$
由于 $T$ 有界，左侧未取绝对值前是紧支有限复测度的 Fourier 变换。这样的变换在正半轴指数衰减只能为零。事实上写成 $\int e^{irt}d\mu(t)$，其正半轴 Laplace 变换在 $\Re z>-1$ 全纯，在 $\Re z>0$ 等于 $\int(z-it)^{-1}d\mu(t)$。去掉包含全部极点位置的虚轴紧线段后，前一半平面仍连通。两个全纯函数在重叠域相等，故可拼成整函数。它在无穷处趋零，必恒零，展开无穷处的级数即得 $\mu=0$。故在 $r=0$ 也为零。$\mathcal T_0$ 普通稠密，$\xi$ 非零，得 $b_\Omega=0$。

这与 08 [质量矩稿 (2)](../../20261211-ising-c4-08-even-spectrum/crest/euler.md#结论)矛盾，该稿在同一有界片上对 $\sigma_d$ 几乎每点给出 $\|B_1-Td\|\ge c_K>0$，即使只读关于 $d$ 的角谱测度的绝对连续分量也成立。故 $\sigma_d(\Omega)=0$。这证得 (1)。

**界限。** 这里排除任意重数的有界角片。未处理每个正测角片上质量角算子都无界的情形，也未消去全局图前件或一般非二原子分支。未由本页推出 Comparator C。
