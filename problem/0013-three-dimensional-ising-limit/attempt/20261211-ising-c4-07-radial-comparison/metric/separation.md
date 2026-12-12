# 两枚近剪切检出维数一响应

[曲率泛函](curvature.md)有非零分离平坦迹核而全局尺度不变。本页证明它在平坦背景的三阶导数不满足真实磁切线的偶混合界。所有测试的支撑两两不交，故不用选择接触。

## 分离三阶变分

写
$$
 L=-\Delta,\quad c=\frac{1}{8},\quad
 d_h=D R[h]=\partial_i\partial_j h_{ij}-\Delta\operatorname{tr}h,\quad
 u_{h,m}=(L+m^2)^{-1}d_h
$$
其中 $h$ 是欧氏度量的对称加性变化。取 $h,k$ 为支撑不交的光滑紧支对称张量，$h_r(x)=h(x/r)$，$k_r(x)=k(x/r)$。$w$ 为支撑远离原点的紧支函数，第三个张量取 $p=2wI$。则 $r\downarrow0$ 时有
$$
 D^3 W_{\mathrm{flat}}[h_r,k_r,p]
   =\frac{r}{\pi^2}\langle d_h,L^{-1}d_k\rangle
                 \int_{\mathbb R^3}w(x)|x|^{-4}\,dx+O(r^2).        \tag{1}
$$

为证，记
$$
 t_h=\tfrac{1}{2}\operatorname{tr}h,\qquad
 B_h(v,z)=\int
  \left[(t_h\delta_{ij}-h_{ij})\partial_i v\partial_j z
                     +(m^2 t_h+c\,d_h)vz\right]\,dx .
$$
$B_h$ 即[弱形式](curvature.md#定义与光滑性) $a_m$ 的一次变分。背景 $R=0$，三测试分离，故 $W$ 的三阶导数恰为
$$
 -\frac{2}{\pi}\int_0^\infty
 \left[B_{h_r}(u_{k_r,m},u_{p,m})+
       B_{k_r}(u_{h_r,m},u_{p,m})+
       B_{p}(u_{h_r,m},u_{k_r,m})\right]\,dm .                     \tag{2}
$$
没有同点的 $D^2\ell$ 项。由三维核 $e^{-m|x-y|}/(4\pi|x-y|)$ 得
$$
 u_{k_r,m}(rz)=u_{k,mr}(z)
              =u_{k,0}(z)+O(mr)
$$
在 $\operatorname{supp}h$ 上成立，且该处 $z$ 的一阶导数一致有界。$u_{p,m}$ 在小球内连同一阶导数有 $C(1+m)e^{-b m}$ 上盖，$b>0$。另在 $\operatorname{supp} p$ 上将两导数移到核，即得 $u_{h_r,m},u_{k_r,m}$ 的 $C^1$ 范数均为 $O(r^3(1+m)^3 e^{-b m})$。故 (2) 第三项为 $O(r^6)$，第一项在 $L^1(dm)$ 中等于
$$
 c r\langle d_h,L^{-1}d_k\rangle\, u_{p,m}(0)+O(r^2).
$$
其梯度部分只给 $O(r^2)$，质量部分只给 $O(r^3)$。第二项交换 $h,k$ 即可。最后用
$$
 \frac{2}{\pi}\int_0^\infty u_{p,m}(0)\,dm
     = (L^{-1/2}4L w)(0)
     =-\frac{4}{\pi^2}\int w(x)|x|^{-4}\,dx
$$
得到 (1)。末式由 $L^{-1/2}$ 的核 $1/(2\pi^2|x|^2)$ 在支撑外求导。

## 给出非零首项

取 $h_{ij}=(\delta_{i1}\delta_{j1}-\delta_{ij}/3)\varphi$，$k$ 取相同矩阵乘 $\psi$，其中 $\varphi,\psi$ 分别为原点和 $e_1$ 附近足够小的非负非零光滑函数。配对 $\langle d_h,L^{-1}d_k\rangle$ 的分离核为 $\partial_1^4(4\pi|x|)^{-1}$，因为所有含 $\Delta$ 的项均支在重合点。此核在 $e_1$ 为 $24/(4\pi)>0$，故配对正。选择 $w\ge0$ 非零即得正的 $r$ 首项。

## 真实切线的限制

若 $W$ 的分离三阶变分为真实磁切线的应力连通三点，或其任意概率平均，则
$$
                    D^3 W[h_r,k_r,p]=O(r^{2\alpha})=o(r).           \tag{3}
$$
确实，由[分离插入 (2)–(4)](../../20261211-conformal-locality/stress/separated.md)把 $h_r,k_r$ 对应的插入各换成范数一致有界的翻号偶壳读数。乘积只读半径 $O(r)$ 的小球。将固定远端 $p$ 作有限分割也换为相应壳读数。由[偶混合](../../20261211-conformal-locality/field/base.md)得 (3)，均值项按连通配对相消。这里 $\alpha>1/2$ 用[严格磁幂](../../20261211-tangent-uniqueness/rigidity/upper.md)。上盖对归一磁切线一致，故也适用于逐条取连通配对后的平均。

这证明 (1) 无法作为实际 Ising 的候选，亦给出一个不需二阶接触的额外检验。尚未推出任一尺度不变几何泛函的非零平坦迹核均会违反 (3)。
