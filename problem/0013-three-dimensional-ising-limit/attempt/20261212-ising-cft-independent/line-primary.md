# 把四枚最近站读成缺陷初级

本页在[线点 (1)–(6)](line-point.md)上另加同列 E，采用[初级双态 (1)](line-spin.md)的所有输入。体点 $\sigma$ 用单位二点归一，原磁场 $X=m_\sigma \sigma$，带线侧用同一单位。取 $n(\theta)=(\cos(\theta/2),\sin(\theta/2))$，$s=\Delta_\sigma$，$d_*$ 为最低奇能量，$b$ 为[最低投影 (4)](line-leading.md)的单位体点系数。则有两分量分离插入 $\boldsymbol\psi$，满足
$$
  \begin{aligned}
       \langle\psi_i(z)\psi_j(w)\rangle
                         &=\delta_{ij}|z-w|^{-2d_*},\\
       \boxed{\quad
       \langle\psi_i(z)\sigma(\rho,\theta,w)\rangle
                         =b\,n_i(\theta)
                    \frac{\rho^{d_*-s}}{(\rho^2+(w-z)^2)^{d_*}} .
                         \quad}
  \end{aligned}                                                             \tag{1}
$$
$\rho$ 为距轴半径。带线场的期望已除去线的真空配分。记
$$
                 a_*=\langle\psi_T(0)B_{1,T}\rangle>0 .
$$
$B_{1,T}$ 是[四站标定](line-site.md)中用原磁单位的体窗。则
$$
       \boxed{\quad
           \Psi_i=\psi_i/a_*,\qquad
           \lim_R k_{tR}/k_R=t^{-d_*}\quad(t>0)
               \quad}                                                       \tag{2}
$$
第二式使用同一探针方差一的格单位。$d_*$ 不涉及任何沿线的接触白噪声归一。

## 任意远观测的替换

在高度 $z$ 附近取与全部其它读数分开的固定球，先用伸缩平移将其化为单位球。由[径向谱 (1)–(2)](line-radial.md)及下一奇谱的正隙，球内单磁点向量有
$$
      [\sigma(\rho,\theta,0)]
           = b\,\rho^{d_*-s} n(\theta)\cdot\boldsymbol v
                      + O_{L^\infty(\mathcal G)}(\rho^{d_*-s+\gamma})
                                                                            \tag{3}
$$
其中 $\boldsymbol v$ 是反射奇偶各一的两个单位最低态，$\gamma>0$。从固定半径小于一的点态缩入即可，最后留一段固定正时间从二次范数平滑到上确界。若点改为 $w=O(\rho)$，首项不变且误差仍有该界，见[单点投影 (4)](line-leading.md)。在缩入前所需点态二次范数在固定分离紧集有界。由球面分隔，(3) 也是给定球外资料的条件均值上盖，点态以磁窗极限理解。因而可对任意远处可积读数使用。

定义 $\psi_T(z),\psi_S(z)$ 为分别取 $\theta=0,\pi$ 时 $\rho^{s-d_*}\sigma(\rho,\theta,z)/b$ 的分离极限。方向 $\pi$ 在切口上按角度递增选定局部提升。对多枚分离插入，逐个取不交球，用 (3) 投影至各自球面资料，剩余各位置的同样估计可继续应用，因为先前的投影也在当前球外。由此存在联合极限，按任意趋近取向给 $n(\theta)\cdot\boldsymbol\psi$。平移与伸缩给 $\boldsymbol\psi$ 在轴上维数 $d_*$ 的协变。对保持轴的 Möbius 变换，在避开极点处，垂距乘局部因子，轴向偏移为 $O(\rho)$，横向方向按法向正交变换的提升改变。用 (3) 即给初级变换律。选提升相差一周时两个分量同改号。

对球外点 $y=(\rho,\theta,w)$，将其反演至球内，与 $\boldsymbol v$ 配对。[最低投影 (4)](line-leading.md)给
$$
                   b\,|y|^{-2s}(\rho/|y|^2)^{d_*-s} n(\theta).
$$
沿轴平移及伸缩得到 (1) 第二式。再让远处体点也趋向轴，即得第一式。两点单位归一至此由径向正交归一落实。

最后在 (3) 中代四个小体窗，$T$ 组合的首项为 $c_* h^{d_*-s}\psi_T$，$c_*>0$，其系数由[四站 (1)](line-site.md)的两枚正权和上半空间的 $\cos(\theta/2)>0$ 给出。$S$ 组合相同。由 (1)，$a_*>0$，且 $E[\psi_i(0)B_{t,i}]=a_* t^{-d_*-s}$。代回[体窗替换 (3)](line-point.md)及换尺 (6)，得到 (2)。例如同一最近格柱上相距 $tR$ 的两站有
$$
                  \lim_R \frac{E_\eta\sigma_\theta(0)
                                 \sigma_\theta(\lfloor tR\rfloor)}
                                   {k_R^2}= a_*^{-2}t^{-2d_*}.
$$
这些比例极限没有去除 $k_R$ 相对原格距可能带有的慢变因子。
