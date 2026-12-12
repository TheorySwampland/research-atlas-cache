# 扣掉白噪声预测后单个磁点的强极限

用[两根靠拢 (1)–(3)](collision.md)、[正高度来源 (2)、(5)](flow.md)、[分离通量 (1)](aperture.md)、[位置矩 (1)–(3)](../screen/moment.md)及全部候选输入。固定实际切线，面报告为
$$
          Y=\sqrt t\,c\,\xi+W,\qquad c=\sqrt b,\qquad 0\le b\le1,
$$
$b$ 确定可测，支在固定有界方片 $D$，$W$ 为独立标准白噪声，$0\le t\le T<\infty$。写 $M_F=E[F\mid Y]$。对 $A=\xi,V$ 定义
$$
 \begin{aligned}
   j_\xi(d)&=K(d),\qquad j_V(d)=-d K'(d)/2,\qquad
   j_A^f(y)=\int f(x)j_A(|x-y|)\,dx,\\
   N_A(f)&=M_{A(f)}-\sqrt t\,M_{W(c j_A^f)} .
 \end{aligned}                                                       \tag{1}
$$
先取实光滑紧支面窗 $f$。第二项是白噪声线性读数的**后验**，单独在趋点时可能发散。

## 结论

$N_A(f)$ 与每个线性报告 $Y(h)$ 正交。取 $\frac12<\gamma<\min(\alpha,2-2\beta)$，
$$
 \boxed{\quad
     \|N_A(f)\|_2\le C_{D,T}\,t^{3/2}
       \left\|c(y)\int |f(x)|\,K(d)(1\wedge d)^\gamma\,dx\right\|_{L^2(dy)}
        \le C'_{D,T} t^{3/2}\|f\|_1,\qquad d=|x-y| .
       \quad}                                                       \tag{2}
$$
存在唯一的连续有界映射 $x\mapsto N_A(x)\in L^2(Y)$，使 $N_A(f)=\int f(x)N_A(x)\,dx$。因而以任一固定光滑概率窗趋点，均在二次空间强收敛，位置在紧集时一致。若 $K(d)=d^{-2\lambda}$，则
$$
       E[(V-\lambda\xi)(f)\mid Y]=N_V(f)-\lambda N_\xi(f)
$$
本身有上述单点极限。这不表示原面上的 $(V-\lambda\xi)(x)$ 是普通随机变量。

正交性直接用[单腿混合二点 (1)](velocity.md)，因为 $E[A(f)Y(h)]=\sqrt t\int c j_A^f h$。以下证明 (2) 及连续性。

## 对一枚正高度来源分部积分

先用有界光滑报告柱 $\Psi(Y)$ 作测试，窗口为非负光滑 $h_j$，各阶偏导有界。写
$$
       B(y,Y)=\sum_j h_j(y)\partial_j\Psi(Y),\qquad
       H(\xi)=E[\Psi(Y)\mid X] .
$$
则 $\nabla_y H=\sqrt t\,c(y)E[B(y,Y)\mid X]$。$H$ 可加适当的非负线性面窗使之递增，故[正高度稿](flow.md)和[位置矩稿](../screen/moment.md)对它按差使用。允许输入窗 $c h_j$ 可测，按[包络稿 (6)](envelope.md#传递)的面积二次逼近即可。

取光滑紧支实权 $\Phi(x,s,y)$，$s>0$，置 $d_s=\sqrt{|x-y|^2+s^2}$。有
$$
 \begin{aligned}
 \left|\int\Phi\,d\mu_H
      -\sqrt t\iiint\Phi(x,s,y)c(y)\,s k_0(d_s)\,
                               E[B(y,Y)]\,dx\,ds\,dy\right|
   &\le C_{D,T} t^{3/2}\|\Psi\|_2\\
   &\quad\cdot
   \left\| c(y)\iint |\Phi(x,s,y)|s k_0(d_s)(1\wedge d_s)^\gamma
                         \,dx\,ds\right\|_{L^2(dy)} .
 \end{aligned}                                                       \tag{3}
$$
特别右侧不需要 $\Psi$ 的导数上界。

核对时先取 $\Phi$ 为有限个乘积的和。在[正高度稿 (5)](flow.md)中用 $A_l^y$ 为近面小磁窗，固定 $l>0$ 足够小，所有 $s$ 都在其上方。给出实际格底面后，用 $W_{u,v}=\Gamma_\xi(\sigma_u,\sigma_v)$ 表这对格磁腿的协方差，$u$ 在 $(x,s)$，$v$ 按 $A_l^y$ 的概率格权平均，再付相应磁单位。按[镜奇稿](marked.md)，
$$
               E[W_{u,v}\Psi(Y_n)]
                   =E W_{u,v}\, E[L_{u,v}(v_t)\Psi(Y_n)]
$$
对任何报告函数成立。$Y_n=\sqrt t\,c_n U+Z$ 是格上标准化报告，$Z$ 是独立标准高斯向量，$v_t=\sqrt t\,Y_n$，$U_i=\sigma_i/(n g_n)$，$c_n$ 取 $c$ 的格胞均值。相应 $B(y,Y_n)$ 在站 $i$ 的格胞取 $n\partial_{Z_i}\Psi(Y_n)$，即窗坐标按 $n^{-1}\sum_i h_j(i/n)Y_{n,i}$ 定义。须在第一项中扣去把 $L$ 换为一的值。

具体以 $d_{i,u,v}$ 表对固定 $i$ 的其余位置求和所用的确定系数，含 $\Phi(u,i/n)$、$\frac{g(l)}l$、两腿磁单位、体格胞体积、$A_l^{i/n}$ 的概率格权及 $E W_{u,v}$，不含 $c_{n,i}$ 和底面格胞面积。令
$$
       Z_i^*=\frac{c_{n,i}}n
                   \sum_{u,v} d_{i,u,v}(L_{u,v}(v_t)-1).
$$
所求格上差就是 $\sqrt t\,E\sum_i Z_i^*\partial_{Z_i}\Psi$。按[两根靠拢 (2)](collision.md)，因 $D_Z L(v_t)=\sqrt t\,D L(v_t)$，
$$
 \|Z_i^*\|_2+\|D_Z Z_i^*\|_{L^2(\ell^2)}
       \le C_T t \frac{c_{n,i}}n
                      \sum_{u,v}|d_{i,u,v}|\,\rho_{u,v}^\gamma ,
$$
其中 $\rho_{u,v}$ 取该稿的镜奇根尺度，在这些支撑上至多 $C(1\wedge d_s)$，先取 $n$ 足够大。在给定原场下对 $Z$ 作两次标准高斯分部积分，有
$$
    E\left|\sum_i(Z_i Z_i^*-\partial_{Z_i}Z_i^*)\right|^2
       = E\sum_i |Z_i^*|^2+
            E\sum_{ij}\partial_{Z_j}Z_i^*\,\partial_{Z_i}Z_j^*
       \le E\sum_i\big(|Z_i^*|^2+\|D_Z Z_i^*\|^2\big).
$$
先在有限个报告坐标上使用，给出与 $\Psi$ 配对的上盖。

固定 $l$ 取格极限。左侧用[整面强收敛][sharp]、固定窗报告联合收敛和高矩截断；$c_n$ 及确定窗口的格胞乘积由面积二次收敛传递。右侧确定系数中，上半空间协方差的普通均值等于镜像二点差，分离位置上一致收敛。随后 $l\downarrow0$，按[正高度稿 (5)](flow.md)和镜像差定标，得到 (3)。一般 $\Phi$ 在固定紧集上以有限乘积和一致逼近，两侧均收敛。注意在上述格上高斯分部积分前先把各乘积合回一份 $\Phi$，所付的是 $|\Phi|$，没有把各项的绝对值分别累加。

## 磁窗与单腿

对于 $A=\xi$，取 $\Phi=f(x)$ 乘高度截断和 $D$ 附近恒一的第二位置截断。$\mu_H$ 的总高度积分给 $E[\xi(f)H]$，按[正高度稿 (2)](flow.md)先作非负两部分。确定项用 $\int_0^\infty s k_0(d_s)\,ds=K(d)$。另有
$$
          \int_0^\infty s k_0(d_s)(1\wedge d_s)^\gamma\,ds
                    \le C K(d)(1\wedge d)^\gamma ,
$$
因 $-rK'(r)\lesssim K(r)$ 及 $2\alpha>\gamma$。于是 (3) 右边有 (2) 所需上盖。

对于 $A=V$，先用两位置互离的面权。在第一位置以[分离通量 (1)](aperture.md)的 $2g(h)A_h^x/h$ 替换点源，取 $h\downarrow0$，(3) 中 $s k_0(d_s)$ 换成 $k_0(d)$，增益换成 $(1\wedge d)^\gamma$。此步先对分离乘积权，再以测度和紧集一致逼近使用一般分离权。取 $f(x)d^2/2$ 乘离对角截断及第二位置截断，按[位置矩 (2)](../screen/moment.md)去掉距离截断。$d^2k_0(d)\lesssim K(d)$，故仍得所需上盖。

两者的确定项都是 $\sqrt t\,E[\Psi W(c j_A^f)]$，由标准高斯分部积分。测试柱在报告二次空间稠密，故得到 (2) 第一式。第二式由 $2\beta-\gamma<1$，所以 $K(d)(1\wedge d)^\gamma$ 在二维局部平方可积，平方积分在 $y\in D$ 时对所有 $x$ 一致有界。

## 从几乎处处到每点

由 (2)，$N_A$ 是从平面面积一次空间到报告 Hilbert 空间的有界算子，故有本质有界的向量值密度。可直接在报告空间取可数正交基，逐坐标使用一次空间对偶，再对有理有限线性组合用共同的算子界。需要去掉逐位置的例外集。

取大方片 $D'$，在其上读常精度 $t$，记相应算子为 $N_A'$。对任何支于 $D'$ 的读权 $0\le b\le1$，可以由完整报告 $Y'$ 乘 $c$，再加独立白噪声乘 $\sqrt{1-c^2}$ 生成 $Y$。则
$$
                          N_A(f)=E[N_A'(f)\mid Y].
$$
因为给定完整报告后，所添噪声独立于旧场和旧噪声。另一方面给定原场，旧噪声为新噪声乘 $c$ 加独立正交部分，故 (1) 的第二项也有该投影关系。

任取原点附近的一个小平移盘 $U$，令 $D'$ 包含 $D+U$。对固定紧集内的 $x$，以 $\phi_h^x$ 表光滑概率磨光。由平移不变性及投影收缩，
$$
 \|N_A(\phi_h^x-\phi_l^x)\|_2^2
         \le |U|^{-1}\int_U
                 \|N_A'(\phi_h^{x+z}-\phi_l^{x+z})\|_2^2\,dz .
$$
将右侧区域扩到一个固定紧集后，与 $x$ 无关。向量值密度的磨光在局部面积二次空间强收敛，故右侧一致趋零。每个磨光连续，极限于是连续，且为原向量值密度的版本。相同论证允许两枚不同形状的概率窗。由 (2) 取限还得 $\sup_x\|N_A(x)\|_2\le C_{D,T} t^{3/2}$。

[sharp]: ../../20261211-tangent-uniqueness/fk/sharp.md
