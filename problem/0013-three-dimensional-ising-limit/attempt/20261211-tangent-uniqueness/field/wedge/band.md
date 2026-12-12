# 任一固定比例的角频带必须有质量

采用[单点余项的纯角差 (1)–(7)](transverse.md)及全部候选前提。本页将 (7) 的角谱下盖局限到任一指定的频带。频率来自单点能量空间内旋转水平动量，和三维体窗的换面角频率不同。

## 结论

取平面正交基 $e_1,e_2$，以 $U_\varphi$ 为二维正向转动，$U_\varphi e_2=(-\sin\varphi,\cos\varphi)$。定义
$$
   d_{X,j}(\rho)=\frac1{2\pi}\int_0^{2\pi}
         e^{-ij\varphi}D_X(U_\varphi(-\rho e_2))\,d\varphi,\qquad
   b_j=\int\|d_{X,j}(1)\|^2\,d\pi(X).
$$
若 C 失败，取 02 的小幂回归测度 $\pi$，则对每个非空有界开区间 $S\Subset(0,\infty)$ 和每个 $\eta>0$，
$$
 \boxed{\qquad
      \lim_{R\to\infty}R^{4\beta-1+\eta}
               \sum_{\{j:j/R\in S\}} b_j=\infty .
 \qquad}                                                            \tag{1}
$$
负轴的同一结论也成立。$R$ 可取任意正实数。因此若有一个这样的固定比例带和一列无界 $R$，在该带有 $O(R^{1-4\beta-\eta})$ 的角谱平方质量上盖，即足以推出 C。没有证明该上盖。

逐条切线的不同 $j$ 属于正交子空间，包括在不同 $\rho$ 上取值时。确实平面同时旋转保持单点能量的 Gram 型及 $D_X$ 的定义，对两枚积分作同一角平移即可。又 $D_X(-p)=\overline{D_X(p)}$，故 $b_j=b_{-j}$。沿用[横向稿](transverse.md#门槛)的缩放，
$$
         \int\|d_{X,j}(\rho)\|^2d\pi(X)=\rho b_j,\qquad
                                         \sum_j b_j<\infty .         \tag{2}
$$
本页在 Fourier 反演中使用 $e^{ip\cdot w}$，不需对径向系数微分。

## 选择三片

先依[换面窄条稿 (2)–(4)](aperture.md)取三矩形 $I,U,J$，沿第一坐标严格依次分开，并要求
$$
         \{z_1-x_1:x\in\overline U,\ z\in\overline J\}
                                                \Subset S.           \tag{3}
$$
这样的片仍可在某个有限正测度集 $E$ 上检出非零内段。事实上 t16w [内段公式 (1)](../../../20261211-conformal-locality/light/single.md)给内段密度在 $0<\ell<r$ 的实解析性。若不恒为零，它在开集 $r-\ell\in S$ 内也不恒为零。取三片中心依次为 $0,\ell e_1,r e_1$，再按窄条稿用可数测试即得。也可在一组已经选定的三片上仅用 (3)，不要求改换窗口。

设 $H=R^{-1+\delta}$，$0<\delta<1/4$ 很小。仍令 $\theta\in[0,H]$，$g_{\theta,s}$ 为横向稿的倾斜时间切片。将该稿的近区改成包含 $\overline J$ 的固定小开邻域 $J'$，使 (3) 在 $U,J$ 同时稍增厚后仍然成立。小角时 $g_{\theta,s}$ 的支撑留在 $U$ 的这份增厚内，且右磁片的斜面投影到 $J'$ 的补集有共同正距。于是横向稿 (4)–(5) 对新的远区仍成立。无穷远处原证明不变，在有界且离右端一份固定余量的片上，对其证明中的 $Z_{L,t}$ 用同一平方标定，得二次界 $C_{J'}t^{3/2-\beta}$。四次界直接以单位参考标记取 $C_{J'}t^{-\beta}$。插值和交叉磁腿的估计照用。这一步用到了横向稿 (2) 中将唯一的梯度放在未来槽，故可以只保留与右片的距离。

## 反演中的角相位

对 $g=g_{\theta,s}$ 及 $x_1g_{\theta,s}$，欲证
$$
  \boxed{\quad \int ds\int d\pi(X)\
      \|\mathbf1_{J'}\mathcal D_X g\|^2
                \le C R^2\sum_{j/R\in S} b_j+O_N(R^{-N})
                     \quad\text{任意 }N .
  \quad}                                                            \tag{4}
$$
范数含 $w$ 和单点能量的二次空间。截取
$$
            |p_1|\le 2R^{1/2},\qquad |p_2-R|\le 2R^{1/2}
$$
内的平滑乘子 $\zeta_R$，在一半宽度上恒一，用两份固定窗乘积缩放。丢掉的部分由横向稿 (6) 后的 Fourier 上盖和 (2) 给任意逆幂，因为 $1+R\sin\theta\le C R^\delta$。留下的 $j/R\in S$ 部分先在全平面按 Plancherel 求平方，由正交性及 (2) 至多
$$
            C R\Big(\sum_{j/R\in S}b_j\Big)\int ds\,\|g\|_2^2
               \le C R^2\sum_{j/R\in S}b_j .
$$
这里 $\int ds\,\|g\|_2^2\le C R$ 直接由三维坐标转动。

对余下的 $j$，固定 $\rho=|p|$，置 $p_2=(\rho^2-p_1^2)^{1/2}$。转动角为 $-\arcsin(p_1/\rho)$。除去固定 Fourier 常数，第 $j$ 项的像是
$$
   \int d\rho\ d_{X,j}(\rho)
     \int dx\,g(x)\int dp_1\
                \frac{\rho}{p_2}\zeta_R(p_1,p_2)\exp(i\Phi),
$$
其中
$$
    \Phi=p_1(w_1-x_1)+p_2(w_2-x_2)-j\arcsin(p_1/\rho).
$$
仅在 $p_2>0$ 的内部使用此式。于是
$$
     \partial_{p_1}\Phi=w_1-x_1-\frac{p_1}{p_2}(w_2-x_2)-\frac j{p_2}.
$$
对 $w\in J'$ 和 $x$ 在窗支撑内，若 $j/R\notin S$，由 (3) 及 $p_2/R=1+O(R^{-1/2})$，
$$
       |\partial_{p_1}\Phi|\ge c(1+|j|/R).
$$
所有 $l\ge1$ 阶的 $\partial_{p_1}^l(\partial_{p_1}\Phi)$ 有 $C_l R^{-l}(1+|j|/R)$ 上盖。振幅的 $l$ 阶导数至多 $C_l R^{-l/2}$。按 $p_1$ 分部 $m$ 次，内积分至多
$$
               C_m R^{(1-m)/2}(1+|j|/R)^{-m}.                      \tag{5}
$$
这一估计只对标量振幅作微分。$d_{X,j}(\rho)$ 的径向位置始终固定。

$\rho$ 的区间长 $O(\sqrt R)$，$g$ 的一次范数至多 $C R$。对任意大的 $m$，先按 $j$ 用正交性与 (2)，再对 $\rho$ 用 Minkowski，(5) 给任意逆幂的平均二次上盖。也可先取有限角频和，再由 (2) 与 Plancherel 取极限。$J'$ 有界，$s$ 的支撑长有共同上盖。故得 (4)。

## 回到转动差

在 $J'$ 内，$\mathcal D_X g$ 和 $\mathcal D_X(x_1g)$ 的组合 $J_g$ 只多有界位置权。用 (4) 代横向稿 (6)，其余步骤相同。仍以 $P_R$ 为真面两磁窄条积，得到
$$
    \left\|E_X[(Q_{X,n_H}(f_R)-Q_{X,n}(f_R))P_R]\right\|_{L^2(E,\pi)}
            \le C H R^{2\beta-5/2+1}
                        \Big(\sum_{j/R\in S} b_j\Big)^{1/2}
                     +o(R^{-2}).
$$
左边至少 $cR^{-2}$，故带中质量至少 $cR^{1-4\beta-2\delta}$。对指定的 $\eta$，取 $2\delta<\eta$ 并保留横向稿 (5) 的严格余量，即得 (1)。式 (1) 的负轴版本已由 $b_{-j}=b_j$ 给出。
