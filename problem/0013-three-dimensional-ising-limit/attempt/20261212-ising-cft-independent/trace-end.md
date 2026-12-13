# 双粒子阈值处没有剩余的迹分布

沿用[密度差 (1)](density-shift.md)和[开段相移 (1)–(4)](delay.md)。另用[偶扇区在 $2m$ 没有质量原子 (1)](no-even.md)。则对支在 $(2m-\delta,2m+\delta)$ 内的任意光滑紧支 $f$，
$$
   \boxed{\quad
       \Theta_K(f)=\int_{E_*(K)}^\infty
                        f(E)\,\partial_E
                         \vartheta\!\left(\sqrt{E^2-|K|^2}\right)\,dE
                    \quad\text{几乎处处 }K .
                     \quad}
 \tag{1}
$$
若 $E_*$ 不在支撑区间内，相应零项按零取。只需 $K$ 很小。特别没有额外的半权、端点原子或更高次导数。这个结论关乎**相减后的迹**，不能只引用 Hilbert 空间的无原子结论。

## 检测单点支撑

固定满足前述纤维结论的 $K$，$E_*=E_*(K)$，$p_*=e^{-TE_*}$。已知 (1) 两侧之差是支在一点 $E_*$ 的有限阶分布，因为右侧由[相移导数 (2)](delay.md)绝对可积。故差是有限个 $\delta_{E_*}$ 的导数的线性组合。直接证明可对测试减去乘截断的足阶 Taylor 多项式，再用收缩到该点的截断及分布阶数界，余项贡献趋零。

在 $E_*$ 的邻域取 $\psi=1$，紧支在所述开段。令 $z=p_*+\lambda$，$\lambda>0$，用
$$
                     f_\lambda(E)=\frac{\psi(E)}{z-e^{-TE}}
$$
在 $E\ge E_*$ 的值检测这个差。对左侧 $E<E_*$ 只需在分母尚为正的邻域保留同一表达式，向更小能量光滑延为零。若任一端点系数不为零，最大导数阶 $j$ 的主项为非零常数乘 $\lambda^{-j-1}$。因此只需证明两份作用均为 $o(1/\lambda)$。

相移积分用 $\lambda |f_\lambda|\le C$ 及支配收敛。对[密度差](density-shift.md)第二行，$\Pi Q\Pi$ 在此纤维为迹类，$\lambda f_\lambda(H_K)$ 强趋零，因为 $E_*$ 无原子。事实上整数动量的非零平移像不到此能量，$E_*$ 的本征投影将落在质量 $2m$ 壳中，故由[无原子 (1)](no-even.md)对几乎处处 $K$ 为零。第一行可换为整份 $\mathcal T_K(z)$，只相差 $O_K(1)$，因为被截去的能量距端点有固定正距，按[光滑函数上盖 (3)](density-shift.md)可作导数一致有界的延拓。高能处相应函数在 $p=e^{-TE}$ 的坐标下为 $1/(z-p)$，至 $p=0$ 仍光滑。

## 先在对称的零相对动量处用正性

现证明
$$
                   \lambda\,\mathcal T_K(p_*+\lambda)\longrightarrow0 .
 \tag{2}
$$
在[相对预解式 (2)](trace-resolvent.md)中，第一项至多对数增长，第二项离开 $q=K/2$ 的任一小邻域后，分母一致离零。$B^*R(z)B$ 的向量核由该稿 (3) 给出，$\lambda R(z)$ 为正收缩且强趋零。对任意紧的向量族这份收敛一致，故远处的积分乘 $\lambda$ 后也趋零。

在 $v=h_K(q)-E_*$ 的共同复小圆内，用[径向密度 (1)](trace-shell.md)的 $Y_K(v,z)$。在此小圆及它的稍小圆中，有
$$
                Y_K,\ \partial_v Y_K,\ \partial_v^2 Y_K
                                    =o_K(1/\lambda).
 \tag{3}
$$
确实外动量向量核在固定小复球的闭子球上全纯，值域相对紧，$\lambda R(z)$ 对它一致趋零。再用 Cauchy，角向体积因子有界全纯。写 $u=T^{-1}\log(z/p_*)\asymp_K\lambda$。由[壳迹 (2)](trace-shell.md)及[零次振幅 (1)](repulsive.md)，$Y_K(-u,z)\to0$。因此 (3) 给
$$
                            Y_K(0,z)=o_K(1).
 \tag{4}
$$
尚不能把 (3) 的一阶界直接乘一次对数。

设 $b(q)=\Phi_K b_K(q)$ 为[传递差](trace-resolvent.md)中 $B$ 的实际向量核。$b_0=b(K/2)$ 与角度无关。在 $v=0$ 处 $Y_K$ 中含预解式的一项为
$$
           \left(\int_{S^1}\frac{\partial_v R_K(0,e)}{2(2\pi)^2}\,de\right)
                        \langle b_0,R(z)b_0\rangle ,
$$
前因子严格正，另一项 $J^* B$ 光滑有界。由 (4)，$\|R(z)^{1/2} b_0\|\le C_K$。**两槽已作对称化**，故 $b(K/2+r e)$ 关于 $r$ 为偶，作为 $v$ 的函数其一阶导数在零处有一致向量范数上界。对上面的一项求导，微分到任一向量时另一向量仍为 $b_0$，从而
$$
                       |\partial_v Y_K(0,z)|\le C_K/\sqrt\lambda .
 \tag{5}
$$
这里用的是 $R(z)$ 在实阈下为正。单凭离谱范数 $1/\lambda$ 不能给 (5)。

现在 $z-d(q)\asymp\lambda+v$。把 (4)、(5) 及 (3) 的二阶项用于相对动量小段，第二项积分的模至多
$$
       C_K\int_0^{v_0}\frac{
              o_K(1)+C_K v/\sqrt\lambda+o_K(1/\lambda)v^2}
                                      {(\lambda+v)^2}\,dv
                            =o_K(1/\lambda).
$$
证得 (2)，遂排除所有单点分布，得到 (1)。此处采用逐 $K$ 的消失，没有用小动量区一致性把极限搬过 $K$ 积分。
