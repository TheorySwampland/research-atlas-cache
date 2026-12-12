# 变温场的磁平方与共同热单位

本页只需某一实际磁切线 $X$ 的[输入](input.md)、[双侧局部比较](local.md)、[偶混合](even.md)与[同一锐窗替换](replace.md)所用的格点和磁场输入。采用体磁窗可免去锐平面重构。考虑真实的齐次模型
$$
      J=\beta_c+\kappa\lambda_R/(3R^3),\qquad
      Y=\mu_\kappa
$$
的零场自由态，$Y$ 指磁场或其律，单位仍用原列 $u_R$。存在性分别见[升温](hot.md)与[降温](selection.md)。若起点为降温单支，先和其翻号取等权和。以下 $Y_{R,e}^J=\lambda_R(A_e-E_J A_e)$ 特指该格点的居中热键，$A_e=\sigma_i\sigma_j$。

## 一枚可测的标尺

给定两枚非负光滑概率窗 $f,g$，支在 $\pm e_1/8$ 附近半径 $1/100$ 的球内，各在中心一邻域严格正。另取单位球内非负光滑概率窗 $\psi$。对任意中心 $z$ 写
$$
 \begin{aligned}
 Z_\rho(z)&=Y(\rho^{-3}\psi((\cdot-z)/\rho)),\\
 U_\rho(z)&=\min\{Z_\rho(z)^2/E_Y Z_\rho^2,L\},\\
 d_Y(\rho)&=\operatorname{Cov}_Y(U_\rho(0),Y(f)Y(g)).
 \end{aligned}
 \tag{1}
$$
只需固定充分大的 $L$，也可最后令 $L$ 经过正整数趋无穷。$Y$ 无须附带 $\kappa$、原磁场或任何尺度换算表。若有[磁平面迹和格层收敛](vacuum.md#先把格上的极限和热带极限对齐)，可把三个窗都放在一个坐标平面，取 $e_1$ 为面内方向，$\rho^{-3}$ 相应换为 $\rho^{-2}$，按平移的平行面取各 $z$ 处的读数。两种约定分别使用，常数未必相同。

为证定义有效，用原临界律 $X$ 解释同一个函数 $U_\rho$，分母仍用 **$Y$ 的数**。记 $\ell_\rho=\Lambda_X(U_\rho)$，取[热荷 (1)](../20261211-tangent-uniqueness/thermal/charge.md)的单位。则
$$
 \begin{gathered}
     \ell_\rho\asymp K_X(\rho e_1)^{-1/2},\\
     \lim_{\rho\downarrow0}\frac{d_Y(\rho)}{\ell_\rho}
       =D_{X,\kappa}
       :=\lim_R E_J\{Y_{R,e}^J X_R(f)X_R(g)\}\in(0,\infty),
                      \qquad i(e)=0 .
 \end{gathered}                                                    \tag{2}
$$
常数 $D_{X,\kappa}$ 可依赖探针 $f,g$，与 $\psi,L$ 和 $e$ 方向无关。特别 $d_Y(\rho)>0$ 对充分小的 $\rho$ 成立。不要求有一个由所有可能输入共享的 $L$ 阈值。

## 换用新方差

$E_Y Z_\rho^2$ 和 $E_X Z_\rho^2$ 均与 $(u_R g_{\rho R})^2$ 的上下极限可比。[局部比较](local.md#图表内二点)给二点上盖及固定小比例子窗的下盖，使用 $2\beta<2$。因此[有界面读数 (2)](cutoff.md)的热荷上下盖对 (1) 仍成立。体窗的证明相同，直接用[磁对热荷 (4)](../20261211-tangent-uniqueness/thermal/charge.md)，不需法线平滑。只要求两个方差可比，未要求其比值的收敛速度。

格上 $U_{R,\rho}$ 指同一个截顶函数，分母不变。设 $\widehat W_{R,\rho}=(U_{R,\rho}-E_J U_{R,\rho})/\ell_\rho$。它满足[局部替换 (1)](replace.md)，即固定缓冲半径 $s>0$，
$$
 \lim_{\rho\downarrow0}\limsup_R
       \|E_J[\widehat W_{R,\rho}(z)-Y_{R,e}^J\mid\mathcal O_s(z)]\|_\infty=0,
            \qquad z=i(e)/R .
 \tag{3}
$$
这里外部 $\mathcal O_s$ 在物理坐标中取。逐项核对更换处如下。

* 由 (2) 第一行，确定性上盖仍为 $C_L P_R(\rho)$，$P_R(s)=p_{1\vee\lfloor sR\rfloor}/p_R$。在临界小盒，秩一传递的格上系数仍趋一，因为除的是原场对该函数的热荷。截顶常数和分母在固定 $\rho$ 时不依赖格距。
* 在半径 $K\rho$ 改回临界的[磁矩比较 (2)](replace.md#尺度相同的磁窗对细微温差稳定)中，$Z_\rho$ 的单位换算比在正紧段内。任一子列再取这个比值收敛，统一次高斯界与各固定阶的矩差趋零给截顶函数差趋零。对体窗，磁点碰撞体元从二维换成三维，估计仅更强。
* 投向 $s$ 时使用同一个[偶混合 (1)](even.md)，最后才送 $K\to\infty$。居中改变的常数不参与振荡。因此 (3) 成立，两类居中标签各自的单标、双标投影上盖也原样成立。

与 $X_R(f)X_R(g)$ 配对，取 $s$ 使外磁窗都留在外部。固定 $\rho$ 时 $\widehat W$ 配对的极限正是 (2) 左侧的比值，(3) 与外读数一致绝对一阶矩表明右侧格点序列有极限，且两极限相同。该格点序列的上盖也可直接由[键振荡 (1)](variation.md)得到。

## 同一对固定探针给正下盖

用[不同温度的平面分离 (1)](disjoint.md#不同温度在同一磁平面上也可分)中的行列式证明，在这里不对中心热键积分。取 $r=R/8$，$x,y$ 处于 $\pm(1+\delta)r e_1$ 的半径 $\delta r/10$ 邻域，构造内两点 $a,b$ 近 $\pm(1-\delta)r e_1$。先依 $\kappa$ 取 $\delta$ 充分小，使两个小窗落在指定正区内。则 $G(x,a)G(y,b)-G(x,b)G(y,a)\ge c_\kappa q_r^2$，由[行列式比较](cell.md#行列式的来源)与[已变温盒热差 (1)](response.md)在这枚指定 $e$ 得
$$
          \operatorname{Cov}_J(\sigma_x\sigma_y,A_e)
                              \ge c_\kappa p_r q_r .
$$
其余区域有 GKS 同号。乘回 $\lambda_R u_R^2$，对两小窗积分，证明 (2)。这一步正性用的是真键，未对截顶磁平方作 GKS 假设。
