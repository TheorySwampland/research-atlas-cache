# 单磁算子在全部倍率上的极值列

取任意非空、换长度单位不变的实际切线族 $\mathcal F$，采用[单磁质量 (1)–(2)](../../light/scalar.md)、[负权纪录 (3)–(5)](../../horizon/hidden.md)、t16v [短真长度幂 (1)](../../../20261211-tangent-uniqueness/harnack/rotation/length.md)和各自输入。沿用[实单位球稿](unit.md)的 $m_X(t),n_X(t)$ 和 $0<\delta_-\le\delta_+<1/4$。$\Lambda$ 是真长度，$\mathcal J=MS$，$S$ 是静止自旋。以下只用单磁子空间，令
$$
   P_X(t)=J_X\mathbf1_{m\le t}J_X^*,\qquad
   T_X(t,r)=\|e^{-\Lambda_X^2/(2r^2)}P_X(t)\|.
$$
$P_X(t)$ 是全内部空间的正交投影。考察判据
$$
         \sup_{X\in\mathcal F,\ 0<t\le1}
                    T_X(t,1)/m_X(t)<\infty .                      \tag{A}
$$
本页把其失败加强到一列实际纤维的双侧上盖，允许对**整个低质量磁空间**使用相同归一。原[负权纪录](../../horizon/hidden.md#失败时的一组必要条件)对全部质量空间的一枚试腿给出单侧上盖。

## 与全一假设的关系

(A) 与将 $e^{-\Lambda^2/2}$ 改用 $\mathbf1_{\Lambda\le1}$ 的判据等价。若 $\mathcal F$ 是非空紧伸缩不变集，且一切等虚度阶数的磁首项在其上恒为一，则在 t16x [质心窗 (1)–(2)](../../../20261211-ising-kac-fold/generator/central.md)的候选前提下 (A) 失败。

为证，置 $Y=X_{[r]}$，约定 $K_Y(d)=K_X(rd)/K_X(r)$。则
$$
        m_X(t)=m_X(1/r)m_Y(rt),\qquad
        T_X(t,r)=T_Y(rt,1) .
                                                                    \tag{1}
$$
第一式直接代入，第二式用[逐切线换元](../../../20261211-ising-c4-02-entropy/review/orbit.md#回到指定纤维)，把 $M_X,\Lambda_X$ 送到 $M_Y/r,r\Lambda_Y$，并保持磁投影。锐窗同样变换。在大于一的质量上，两份判据皆由 $m_X(t)\gtrsim1$ 自动成立。锐窗到 Gaussian 用 $1$ 和 $r=2^j$ 上的分带，放宽半径只付 $C r^{\delta_+}$，被指数吸收。反向在锐窗上乘 $e^{1/2}$ 即可。

故若 (A) 成立，对每个 $X$ 及 $0<r\le1$，取 $U_X=J_X[e^{-m^2}]$，在 $m\le1$ 及其上二幂带用 (1) 的锐窗版，得
$$
         \|\mathbf1_{\Lambda_X\le r} U_X\|
                        \le C/m_X(1/r).
$$
此波有全部固定正阶质量图的共同上盖，且与磁点的配对有共同正下界，见[磁谱累计 (4)](../../horizon/confined.md#长度截断)。与质心窗 (2) 的 $p=0$ 矛盾。本页不需反向的全一推论。

## 双侧纪录和全部输入

固定 $0<\gamma<\min(\delta_-,\beta_0)$，其中 $\beta_0$ 是 t16v 的短真长度幂。若 (A) 失败，可取 $X_i\in\mathcal F$、$t_i\downarrow0$、$\lambda_i=T_{X_i}(t_i,1)$，满足
$$
 \boxed{\begin{aligned}
       &m_{X_i}(t_i)=o(\lambda_i),\qquad \lambda_i\to0,\\
       &T_{X_i}(t_i,r)\le\lambda_i\,d(r),\qquad
              d(r)=\max(r^\gamma,r^{\delta_+})\quad(r>0).
 \end{aligned}}                                                     \tag{2}
$$
定义 $P_i=P_{X_i}(t_i)$。每个 $w\in\operatorname{Ran} P_i,\ \|w\|\le1/\lambda_i$ 同时满足
$$
  \boxed{\begin{aligned}
     \|\mathbf1_{\Lambda\le r} w\|&\le e^{1/2} d(r),&
       \|(1+\Lambda)^{-\sigma}w\|&\le C_\sigma\quad(\sigma>\delta_+),\\
      \mathcal J w&=0,&
       \|M^s w\|&\le t_i^s/\lambda_i=o(1)\quad(s\ge\delta_+).
  \end{aligned}}                                                    \tag{3}
$$
选择实的 $w_i$ 使 $\|w_i\|=1/\lambda_i$、$u_i=e^{-\Lambda^2/2} w_i$ 的范数趋向一。则
$$
 \boxed{\begin{aligned}
       &\gamma\le\liminf_i\|\Lambda u_i\|^2
                        \le\limsup_i\|\Lambda u_i\|^2\le\delta_+,\\
       &\|M u_i\|^2-\|\Lambda u_i\|^2\longrightarrow0,\qquad
        \|P_i e^{-\Lambda^2}w_i-\lambda_i^2w_i\|=o(\lambda_i).
 \end{aligned}}                                                     \tag{4}
$$
不要求 $P_i$ 与任何长度窗对易。特别 (3) 还允许把 $w_i$ 换成 $f_i(M)w_i$，$|f_i|\le1$ 任意。

证明。由 t16v 的结论对锐窗用 $|\mathcal J|=0$，再按 Gaussian 分带，有 $T_X(t,r)\le C\min(1,(rt)^{\beta_0})$。固定 $X,t$ 且 $T_X(t,1)>0$，$T_X(t,r)/d(r)$ 在两端趋零并且连续，因 Gaussian 乘子在正半径上算子范数连续。取最大点 $r_*$。按 (1) 转至 $Y=X_{[r_*]},t'=r_* t$，有
$$
   \frac{T_Y(t',1)}{m_Y(t')}
       \ge \frac{T_X(t,1)}{m_X(t)}d(r_*)m_X(1/r_*)
       \ge c\,\frac{T_X(t,1)}{m_X(t)} .
$$
末步在 $r_*\ge1$ 用 $\delta_+$，反侧用 $\gamma<\delta_-$。另由 $d(r_*r)\le d(r_*)d(r)$ 得 (2) 第二行。从违反列逐项这样选出，$t'$ 必趋零，因为 $T\le1$，故 $\lambda_i\to0$。取子列即得 (2)，(3) 随之成立。

极值向量可按楔内部实结构取实。对 $F_i(s)=\|\exp(-e^{-2s}\Lambda^2/2)w_i\|^2$，$|s|\le1$ 时前两阶导数由 (3) 在长度上分带得到统一界。由 $F_i(0)\to1,\ F_i(s)\le d(e^s)^2$，分别取正、负步长并最后令步长趋零，得 $2\gamma\le\liminf F_i'(0)\le\limsup F_i'(0)\le2\delta_+$。因 $F_i'(0)=2\|\Lambda u_i\|^2$ 得 (4) 首行。次行质量等式用[负权纪录](../../horizon/hidden.md#一次取纪录)相同的
$$
       \|M g(\Lambda) w\|^2
          =\Re\langle M^2 w,g(\Lambda)^2 w\rangle
                                  +\|g'(\Lambda) w\|^2              \tag{5}
$$
及 (3)，$g(x)=e^{-x^2/2}$。最后在 $\lambda_i w_i$ 上用正收缩 $A_i=\lambda_i^{-2}P_i e^{-\Lambda^2}P_i$，有 $\langle1-A_i\rangle\to0$，故 $\|(1-A_i)\lambda_i w_i\|\to0$。

## 实局域到磁质量的范数

固定 $R<\infty$ 和离开 $b=0$ 的外紧矩形 $K_0$。对 $V_R$ 实单位球，$\xi_m$ 为[局域磁压缩 (1)](jet.md)的单磁分量。则
$$
 \boxed{\quad
      \sup_{\Psi\in V_R,\ \|\Psi\|\le1}
        \sup_{(b,k)\in K_0}
         \left(\int_{m\le t_i}|\xi_m(\mathbf p_m(b,k))|^2
                                    d\rho_{X_i}(m)\right)^{1/2}
                                  =o(\lambda_i) .
       \quad}                                                       \tag{6}
$$
任意固定阶的 $b,k$ 导数同样成立。因此外矩形内无需将测量波约束成外变量与内变量相互独立的简单张量。

确实在 (3) 的整个球上用[实单位球 (1) 的证明](unit.md#去掉测试和输入截断)，取 $\delta_+<\sigma<1/2$、$\delta_+<s<1/2$。$A(w)\le C m_{X_i}(t_i)\|w\|=o(1)$ 由小端二幂带的滑动幂求和，$H_s(w)=o(1)$ 由 (3)。于是该稿的两枚空间 Fourier 变换在复紧集连同每阶导数一致趋零。换回外变量的误差只付 $C_{j,K_0,R} H_s(w)$，由该稿末式对 $b,k$ 求导，质量修正仍为 $O(m^2)$。在每个外点取全部 $\|w\|\le1/\lambda_i$ 的对偶上确界即为 (6)。没有把简单张量上一致小量直接当成完整单位球上的上盖。
