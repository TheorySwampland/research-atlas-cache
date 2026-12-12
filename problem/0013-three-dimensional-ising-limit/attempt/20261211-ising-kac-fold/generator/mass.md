# 楔标准实空间对伸缩修正的联合谱限制

**条件定理。** 用本端[楔对偶 (1)–(3)](../modular/wedge.md)、[质量谱 (7) 前](loss.md)、[单半面 (1)](side.md)、[有号上盖 (1)](scalar.md)、[物理接触 (11)](contact.md)、[谱连续版本 (1)、(4)](node.md)、[逐槽稿 (1)–(5)](velocity.md)和它们的候选前提。固定一条实际归一切线 $X$。令 $A$ 是非负物理生成元，$\mathbf p$ 为水平动量，$\mathfrak m=(A^2-|\mathbf p|^2)^{1/2}$。假设
$$
        V(\mathbf1_{(0,1)^2})\in \mathcal K(W_+),
       \qquad W_+=\{(\tau,x):x_1>|\tau|\}.                          \tag{H}
$$
$\mathcal K$ 是相应实时间楔代数自伴元作用于真空的实闭包。没有假设同侧面可测性、递增性或圆盘代数实闭包。下文**未证明 (H)**。

## 矩阵质量谱

置 $R_1=\xi,\ R_2=V$。存在局部有限的正半定实对称二阶矩阵测度 $\rho(dm)$，$m\in[0,\infty)$，满足
$$
 \boxed{\quad
  \langle R_i(f),G(\mathbf p,\mathfrak m)R_j(l)\rangle
       =\int\overline{\widehat f(p)}\widehat l(p)
          G(p,m)\,\frac{\rho_{ij}(dm)}{2\sqrt{|p|^2+m^2}}\,
                            \frac{d^2p}{(2\pi)^2} .
 \quad}                                                            \tag{1}
$$
$G$ 可为任一有界联合谱乘子，窗可取任意复 Schwartz 函数。$\rho_{11}$ 即原磁质量谱。设 $c_X$ 为真面磁谱，$n_X$ 为 $N=(1-\Pi_{\mathcal M})V$ 的水平谱密度，$\mathcal M$ 为真面原始磁窗闭张成。接触系数沿用[物理接触](contact.md)。则对每个 $r>0$ 和 $|p|=r$，
$$
 \boxed{\qquad
   \frac{n_X(p)}{c_X(p)}
        \asymp k_2(X_{[1/r]})-h(X_{[1/r]})^2 .
 \qquad}                                                           \tag{2}
$$
常数可共同取。特别地，在 (H) 下，接触矩阵退化、任一非零水平动量出现谱零点、体场有尺度律三件事等价。另有
$$
 \boxed{\begin{split}
      h(X_{[t]}) &= 1-\frac{\pi t^2 K_X(t)}{a_X(t)},\qquad
               a_X(t)=2\pi\int_0^t r K_X(r)\,dr,\\
      2\rho_{12}&=\rho_{11}+\partial_m(m\rho_{11}) .
 \end{split}}                                                      \tag{3}
$$
末式取全实轴分布，测度在负半轴补零。特别，纯幂二点给出 $h=\Delta_2$，却没有直接强迫 $k_2=h^2$。

## 有界质量段的空间接触

首先 (H) 蕴涵对任意直接以半面为零时截面的楔 $W$，任意紧支于该开半面的实光滑窗 $f$，有 $V(f)\in\mathcal K(W)$。逐项使用[单半面稿 (1)](side.md)中混合后的求和。该证明第一节只用闭实线性和沿正法向或切向的平移保持包含，这对楔实空间由代数包含成立。于是每个半径 $b$ 的径向概率窗的像属于将半面向外放宽 $b$ 后的楔实空间。按 $f$ 平移积分取 $b\downarrow0$ 即得。$\xi(f)$ 也满足，直接用面乘法和截断。

对有界 Borel 集 $E\subset[0,L]$，$P_E=\mathbf1_E(\mathfrak m)$ 保持每个所述楔的实空间。因为质量与全部时空平移、推进及相应反线性模共轭对易，应用[实空间半圈](../modular/wedge.md#实空间的半圈)后的不动点表示。若实窗 $f,l$ 可由一条直线以严格正余量分开，则
$$
       \operatorname{Im}\langle R_i(f), e^{i\tau A}P_E R_j(l)\rangle=0
                       \qquad (|\tau|\text{ 充分小}).
$$
的确，可在分隔直线两侧稍留余量分别取楔，足够小的时间平移仍容于相对的两个公用楔内。用楔对偶或自伴元对易即可。由有界质量及窗平移光滑性，$P_E R_j(l)\in\operatorname{Dom} A$。对上式取零时导数。$A$ 及 $P_E$ 保持实函数，故得到
$$
                    \langle R_i(f), A P_E R_j(l)\rangle=0 .        \tag{4}
$$

此型的水平 Fourier 乘子 $s_E^{ij}$ 是局部可积函数，且
$$
            |s_E^{ij}(p)|\le C\sqrt{|p|^2+L^2}\ c_X(p).
$$
确实先在任意紧频带取 Fourier 窗在带内恒一，以其平移卷积表示各窗，再用联合谱正性和[有号上盖](scalar.md)即得。由[面磁谱 (2)](spectrum.md)该上界在无穷远至多为 $C_L |p|^{2\beta-1}=o(|p|)$。由 (4)，其逆变换支在零点。取任何避零点的小圆盘和原点附近磨光核作两测试即可。支在单点的分布给多项式乘子，这里的增长迫使
$$
                      s_E^{ij}(p)=\rho_{ij}(E)/2
                         \quad\text{几乎处处}.                       \tag{5}
$$
在 (5) 两侧与同一枚非零实窗的 Fourier 模平方积分可知，$\rho$ 对 $E$ 可列可加并且矩阵正半定。由平移谱截断先得到 (1) 右边乘 $\sqrt{|p|^2+m^2}$ 的版本，针对有界质量、紧水平频带上的矩形，再对有界 Borel 函数成立。去掉 $A$ 在避零频带没有困难。水平零频没有原子，由磁上盖及平移混合。于是穷尽并用 Cauchy 得 (1)。这一步没有先求任何一根 $V$ 的推进导数。

## 接触与非零动量

由 (1) 在 $G=1$ 的两根平方型中计算
$$
 n_X(p)=\inf_{\lambda\in\mathbb R}
       \int\frac{u_\lambda^{\mathsf T}\rho(dm)u_\lambda}
                    {2\sqrt{|p|^2+m^2}},
           \qquad u_\lambda=(-\lambda,1)^{\mathsf T}.
                                                                    \tag{6}
$$
这是对每个 $p$ 在磁方向作投影，最优 $\lambda=v_X(p)$。各积分在 $|p|>0$ 连续，由 (1) 在任一紧带及权的比较即得，故可取点值。令
$$
              H_X=\begin{pmatrix}1&h(X)\\ h(X)&k_2(X)\end{pmatrix}.
$$
在 (1) 中插入 $1-P_t$，取水平零频极限。对角项随 $|p|\downarrow0$ 单调增加，且乘子一致有界，按[接触 (2)、(11)](contact.md)和长度换元得到
$$
             a_X(t)H_{X_{[t]}}=
                   \int \frac{1-e^{-tm}}{2m}\,\rho(dm) .            \tag{7}
$$
对角项极限可由宽窗取到，混合项按极化。$m=0$ 的权定义为 $t/2$。在 $t=1/r$，(7) 的权与 (6) 的权以绝对常数双向可比。对所有 $u_\lambda$ 同时使用再取下确界，磁对角项也同样比较，得到 (2)。若有任意一处取零，按 (6) 或 (7) 中权的严格正性，固定一个最优 $\lambda$ 后必有 $u_\lambda^{\mathsf T}\rho u_\lambda=0$。由 (1) 即得 $V=\lambda\xi$，应用[逐槽尺度判据](velocity.md)及其反向完成。

## 混合质量谱

由 (1) 及平面二点，$K_X(r)=(4\pi r)^{-1}\int e^{-mr}\rho_{11}(dm)$，将 $\rho_{11}$ 换为 $\rho_{12}$ 得到 $-rK_X'(r)/2$。这一步可直接用三维有质量 Green 核在零时限制的 Fourier 变换。绝对收敛来自 (7) 的 $t=1$，它给 $\int(1+m)^{-1}\operatorname{tr}\rho(dm)<\infty$。故
$$
        2\int e^{-mr}\rho_{12}(dm)
                 =\int e^{-mr}(1+mr)\rho_{11}(dm) .
$$
用在右半平面的全纯延拓及固定正实部处的 Fourier 唯一性得 (3) 末式。再在 (7) 消去权分母，写 $(1-e^{-tm})/(2m)=\frac12\int_0^t e^{-sm}ds$。混合项于是为 $2\pi\int_0^t s(-s K_X'(s)/2)ds=a_X(t)-\pi t^2 K_X(t)$。左端即为 $a_X(t)h(X_{[t]})$，得 (3) 首式。

还有一项正则性限制。正性给 $\rho_{12}=b\,\rho_{11}$，$b^2\rho_{11}\le\rho_{22}$。在 $m>0$ 的每个紧内区间，$m\rho_{11}$ 的分布导数是测度，因而自身为局部有界变差函数乘 Lebesgue 测度。具体地，对导数测度取一维原函数，相减只剩常数。因此可写 $\rho_{11}=w(m)dm$，且按 (3) 有局部绝对连续代表，满足
$$
         m w'=2(b-1)w,\qquad
                 \sqrt w\in H^1_{\rm loc}((0,\infty)).
$$
最后一项用 $\sqrt{w+\epsilon}$ 的导数上盖和 $b^2 w\,dm\le\rho_{22}$，送 $\epsilon\downarrow0$。原点亦无磁原子，因为 $rK_X(r)\to0$ 于 $r\to\infty$。这些都是 (H) 的必要条件。质量滤波保楔实空间，不能由这里的推导将 (H) 自动升级成[圆盘实域判据](disk.md)。
