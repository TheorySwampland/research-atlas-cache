# 原格单盘和一枚自旋的同尺度判据

Lacia，ising-02。固定三维各向同性最近邻单位耦合、精确临界、零场无限体积自由态，目标为 [Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。采用[中心比较图 (1)–(5)](center.md)、[中心等号到单腿相位 (1)–(2)](resolve.md)、[原格圆盘矩阵 (2)–(5)](disk.md)、[原格回归 (6)](../balance/return.md#正性和较弱的端点条件)及各自候选前提。反向另取[固定切线的区间图 (3)](interval.md#两条半轴的图相交)。这里圆盘与热时同尺度，圆盘的实时间中心为零。

## 原格定义

令 $R$ 取正整数，$I_R=\{z\in\mathbb Z^2:|z|<R\}$ 位于零层，矩阵指标 $a,a'$ 取遍圆盘内自旋图样。令 $J_0(a)$ 表把 $I_R$ 内图样替换为 $a$ 后，零层内至少有一端在 $I_R$ 的键在 Gibbs 指数中的和，$B_-(a)$ 表其与负一层之间的竖键指数和。取
$$
 \begin{aligned}
    W_{aa'}&=\mathbf1_{\{\sigma_{I_R}=a\}}
       \exp\big([J_0(a')-J_0(a)]/2+B_-(a')-B_-(a)\big),\\
    \rho_{aa'}&=E[W_{aa'}],\qquad
    D_{aa'}=E[W_{aa'}\sigma_{Re_0}].
 \end{aligned}
$$
$e_0$ 为正法向。$\rho$ 是实对称正半定矩阵，迹一。取它的任一实正交归一特征基，在该基下记 $\rho$ 的特征值为 $\lambda_i$，$D$ 的矩阵为 $\widetilde D$。用原格二点 $G(z)=E[\sigma_0\sigma_z]$ 定义
$$
         B_R=
          \frac{2}{G(2Re_0)}
          \sum_{\lambda_i+\lambda_j>0}
                         \frac{\widetilde D_{ij}^{\,2}}{\lambda_i+\lambda_j}.
$$
在所列候选输入下，
$$
 \boxed{\qquad
           \text{完整 C}\quad\Longleftrightarrow\quad
                  \limsup_{R\to\infty} B_R\le1 .
       \qquad}                                                     \tag{1}
$$
若 C 成立，实际有 $B_R\to1$。若 C 失败，则 $\limsup_R B_R>1$。**尚未从原格比较证明右侧。** 与[未来锥的圆盘式](disk.md)相比，已消去独立的时间参数、复幂和 Bernstein 替换。全部 $W$ 非负，插入只用一枚自旋。矩阵维数仍为 $2^{|I_R|}$。

## 连续圆盘读数

令 $\mathcal G_X$ 为增广菱形网在零时中心、半径一的开菱形上的闭真空图，$R_X^\circ$ 为投影的第一块。取实际切线 $K_X(1)=1$，$\psi_1=X(ie_0)\Omega$，置
$$
                 Y^\circ(X)=
                     \langle\psi_1,(2R_X^\circ-1)\psi_1\rangle .
$$
则
$$
           \limsup_{R\to\infty} B_R
               =1+\sup_X\frac{Y^\circ(X)}{K_X(2)} .                \tag{2}
$$
事实上按[圆盘稿 (2)](disk.md#圆盘上的矩阵与伴随)用 $v=T_R\sigma_0$，即得 $D$ 的定义，且 $\|v\|^2=G(2Re_0)$。在格上先除以 $\sqrt{G(Re_0)}$ 取强极限 $\psi_1$，再除归一范数即可。按该稿[两侧图逼近](disk.md#原格图的两侧逼近)，每一枚切线的读数都是沿实现列的下极限下盖。上极限沿子列至多是该切线在每个半径 $1+\epsilon$ 上的归一读数。用换单位，把半径 $1+\epsilon$ 盘和 $\psi_1$ 换为另一枚实际切线的单位盘和 $\psi_{1/(1+\epsilon)}$，波仍按自身范数归一。与单位热时的归一读数差至多 $C\epsilon$，因投影为压缩且点波在内紧热时有共同能量矩和范数正下盖。送 $\epsilon\downarrow0$ 即得 (2)。这里对上、下两侧都直接使用了整个原格矩阵图，允许矩阵阶数随 $R$ 增大。

若 C 成立，唯一实际切线有某个磁维数 $\Delta\in(1/2,3/4)$。由[固定切线的区间图 (3)](interval.md#两条半轴的图相交)平移到中心为零，实际图投到时间轴两槽恰是 $(-1,1)$ 的比较图。由[中心比较图 (1)](center.md#纯幂上的最优投影)取 $\eta=\Delta-1/2$，投影模平方为原模平方的一半。故 $Y^\circ=0$，且上段沿实现列的下极限给 $B_R\to1$。

## 有号比较与严格性

以下只假定 $Y^\circ\le0$ 对全部实际切线成立。以 $S_X(E)=2\pi\rho_X((0,E])$ 表时间轴谱权。选
$$
             0<d_0<\alpha-1/2\le\beta-1/2<d_1<1/4 ,
$$
其中 $\alpha,\beta$ 是共同滑动幂。任取 $d\in[d_0,d_1]$，用[中心比较图](center.md)的 $g,F_d,k_d,I_d$。在时间轴两槽组成的整条能量轴上，权为 $S_X(|E|)$，$g$ 表 $(\psi_1,0)$。按[等号稿首节](resolve.md#等号条件)，$F_d\in\mathcal G_X$。若 $\Pi_X$ 是实际图投影，勾股等式给出
$$
             0\ge Y^\circ(X)= I_d(S_X)+2\|\Pi_X g-F_d\|^2.         \tag{3}
$$
此处 $I_d$ 等于 $\|g\|^2-2\|g-F_d\|^2$，故只依赖二点。$I_d$ 在切线集上连续。确实 Laplace 唯一性及共同幂给磁质量的模糊收敛和小质量端控制，所以累计谱在极限的连续点收敛。用 $k_d$ 的共同两尾上盖即可。

取
$$
             A_{d,X}(x)=e^{-2dx} S_X(e^x).
$$
对任意 $s\in\mathbb R$，$\sigma_s X=X(e^s\,\cdot)/\sqrt{K_X(e^s)}$。由 $S_{\sigma_s X}(E)=S_X(e^{-s}E)/(e^s K_X(e^s))$，
$$
     \int k_d(u)A_{d,X}(x+u)du
                =e^{-(1+2d)x}K_X(e^{-x})\, I_d(S_{\sigma_{-x}X})
                \le0 .                                            \tag{4}
$$
如果左边对所有 $x$ 为零，则由 (3) 在整条轨道上 $\Pi_{\sigma_{-x} X}g=F_d$。换回同一枚切线，即得[中心等号 (1)](resolve.md#等号条件)对每个半径成立，故 $X$ 为整场固定点。因此对每个非固定 $X$ 及每个固定 $d$，(4) 至少在一段 $x$ 上严格。

## 两端回归

取[比较稿 (5)](center.md#不需要二次原函数逐点定号)的 $m_L$，固定其中充分大的 $L$，令
$$
       H_{d,X}(x)=\int_{\mathbb R}
                   (m_L*P_d)(u) A_{d,X}(x+u)du .
$$
由该稿 $-P_d''=k_d$ 和 (4)，
$$
  H_{d,X}(x)>0,\qquad
  H_{d,X}''(x)=-\int_{\mathbb R}m_L(t)
                \int_{\mathbb R} k_d(u) A_{d,X}(x+t+u)du\,dt
                  \ge0.
$$
$X$ 非固定时二阶导数处处严格正，因为 $m_L>0$。两次导数都可移到卷积核上，且
$$
       H_{d,X}(x)\le C\big(
           e^{(2\alpha-1-2d)x}+e^{(2\beta-1-2d)x}\big).
$$
右边两指数绝对值均小于 $1/2$，而 $m_L$ 两尾指数率 $a>1/2$，故绝对收敛、关于 $X$ 的连续性和关于 $d$ 的实解析性都由同一支配证明，参数可在内紧段外稍加厚。特别 $H_{d_0,X}$ 在负无穷趋零，$H_{d_1,X}$ 在正无穷趋零，由正性和凸性有
$$
                   H'_{d_0,X}(0)>0>H'_{d_1,X}(0) .
$$
置 $U(X)=\int_{d_0}^{d_1}\mathbf1_{\{H'_{d,X}(0)>0\}}dd$，则 $U$ 连续有界，因每枚 $X$ 时指标的分界只含解析函数的有限个零点。伸缩 $\sigma_s$ 将 $H_{d,X}(x)$ 换成 $H_{d,X}(x-s)$ 乘正常数。故 $U(\sigma_1 X)<U(X)$ 在非固定集上成立。确实在 $x=-1/2$ 选 $H'_{d,X}(x)=0$ 的某个 $d$，严格凸性使该参数及其某邻域在 $x=-1,0$ 的符号严格相反，其余参数都不能反向。

若 C 失败，用[原格回归 (6)](../balance/return.md#正性和较弱的端点条件)的非零回归测度。$U-U\circ\sigma_1$ 在其支撑的非固定集上严格正，负部为零，故应可积且积分为零，矛盾。这给 (1) 的充分方向。此方向没有预先使用球反射或二点纯幂。
