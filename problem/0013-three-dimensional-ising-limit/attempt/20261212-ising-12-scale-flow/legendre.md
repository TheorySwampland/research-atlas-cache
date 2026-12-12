# 球面平均在真实长度窗中精确提取静止自旋

Lacia，ising-12。固定题定三维单位键最近邻、精确临界、零场、无限体积自由态的任一实际磁切线 $X$，增广网。使用 t16y [全重数零长度系数 (1)–(3)](../20261211-scale-rigidity/sphere/transverse.md)、02 [全角 Hankel (1)–(3)](../20261211-ising-c4-02-entropy/front/hankel.md)及各自候选输入。只在上述稿的正质量条件下读。把 $\lambda>0$ 固定，$v\in\mathcal B_\lambda$ 的实验室空间角频 $m=0$，这里 $\mathcal B_\lambda$ 是全部光向上谱至多 $\lambda$ 的共同带。在无旋转推进标架，$M>0$ 为质量，$S=j\in\mathbb Z$ 为有号静止自旋，$f_j(E)$ 为径向振幅，以 $dE$ 在 $E\ge M$ 上积分，再对质量、角及全部重数直积分。以 $\Lambda$ 表真实内部长度。

## 结论

取偶质量窗 $\chi$，其 Fourier 原像光滑支在 $[-r,r]$，$|\chi(M)|\le C e^{-c M^\alpha}$，$1/2<\alpha<1$。则
$$
 \boxed{\quad
      T_0 v=\int_{-1}^1 F_0(M C)\frac{dC}{2},\qquad
       \chi(M)T_0 v\in E_{\Lambda\le r}\mathcal K
                              \cap E_{S=0}\mathcal K .
       \quad}                                                       \tag{1}
$$
$F_0$ 是 $f_0(E)$ 的整延拓。$T_0 v$ 只先在正紧质量带定义，并不要求它本身是二次向量。取 $\chi(M)=\chi_0(\lambda M)$，$\chi_0$ 固定如上，另有
$$
 \boxed{\quad
        \|\chi_0(\lambda M)T_0 v\|
                   \le C_{\chi_0}\sqrt\lambda\,\|v\| .
        \quad}                                                      \tag{2}
$$
特别若 $\chi_0$ 的 Fourier 原像支在 $[-1,1]$，这里是 $\Lambda\le\lambda$ 与零自旋的真正交。磁奇输入仍为奇，可用 06 [短长度 (1)](../20261211-c4-06-exterior-response/disk/short.md)。这一点没有假定 $\Lambda$ 与 $S$ 对易。

更一般地，置 $n=|j|$，
$$
       F_j(E)=(-1)^j f_j(E)/(E^2-M^2)^{n/2}
$$
取所引整延拓。任取非负整数 $n,p$，定义 $T_{n,p}v$ 只留 $|j|=n$ 的全部重数，在这些行上给
$$
 \boxed{\begin{aligned}
       (T_{n,p}v)_j
            &= M^{2n+p}\int_{-1}^1
                   C^p(1-C^2)^n F_j(M C)\,\frac{dC}{2},\\
       \chi(M)T_{n,p}v
            &\in E_{\Lambda\le r}\mathcal K
                                \cap E_{|S|=n}\mathcal K .
 \end{aligned}}                                                      \tag{3}
$$
$T_{0,0}=T_0$。所得两份有号行须合读。对固定 $n,p$，(2) 中改用 $T_{n,p}$ 后右侧乘 $\lambda^{-n-p}$ 及一个只依赖 $n,p,\chi_0$ 的常数。

## 空间球上的消去

沿用全重数稿的 $D_n(E,z)$，
$$
  D_0=1,\quad D_1=E-zM^2,\qquad
  D_{n+1}=2(E-zM^2)D_n-(E^2-M^2)D_{n-1}.
$$
写 $G_z(E)_j=D_{|j|}(E,z)F_j(E)$ 和 $w_{l,q}=[z^l E^q]G_z(E)$，$q$ 数的是**总** $E$ 次数。已知每个 $w_{l,q}$ 在上述质量窗后有长度支撑 $\Lambda\le r$。也允许将窗乘任一固定非负偶质量幂，因 Fourier 原像支撑不增，快降指数仍可保持。

令 $(C,X_1,X_2)$ 在单位二球面取归一面积律。写
$X_1+iX_2=\sqrt{1-C^2}\,e^{i\theta}$。取
$$
                 E=M C,\qquad z=(C-iX_1)/M .
$$
则 $E-zM^2=iM X_1$，$E^2-M^2=-M^2(1-C^2)$，由递推即得
$$
       D_n(M C,(C-iX_1)/M)
            =(iM)^n(1-C^2)^{n/2}\cos(n\theta).
$$
固定任一齐次 $k$ 次多项式 $A(C,X_1,X_2)$。球均值有
$$
 \boxed{\begin{aligned}
    M^k\,\mathbb E[A\,G_{(C-iX_1)/M}(M C)]
        &=\sum_{l,q\ge0} c_{lq}(A)\, M^{k+q-l}w_{l,q},\\
    c_{lq}(A)&=\mathbb E[A\,C^q(C-iX_1)^l],\\
    c_{lq}(A)&=0\quad\text{除非 } k+q-l\in 2\mathbb Z_{\ge0}.
 \end{aligned}}                                                      \tag{4}
$$
最后一式可由 $(C-iX_1)^l$ 是调和齐次多项式直接得出。等价地，在球面偶矩的配对中，该因子内任意两线性槽自配为零，故必须由其余 $k+q$ 槽各配一槽，再两两配完。特别 $A=1$ 时，先对 $\theta$ 积分给 $c_{lq}(1)=\int_{-1}^1 C^q P_l(C)\,dC/2$，$P_l$ 是 Legendre 多项式。也可用生成函数把 $(1-t(C-iX_1))^{-1}$ 对 $\theta$ 平均，结果是 $(1-2Ct+t^2)^{-1/2}$。

取 $A=1$，左侧仅剩 $j=0$，得到 (1)。取 $A=C^p\Re[(X_1+iX_2)^n]$，次数 $k=n+p$。左侧按圆周正交只剩 $|j|=n$，值为 $i^n/(2-\mathbf1_{n=0})$ 乘 (3) 的第一行。右侧每个非零项在乘 $\chi$ 后都是真长度窗向量。以下说明可用闭性。

## 全重数下的可和性

给定 $M>0$ 和一行 $j$，令 $a_j(M)=\|f_j\|_{L^2((M,\infty),dE)}$，保留重数范数。由 02 Hankel 稿在 $m=0$ 的最高项，$x^n F_j(M+x)$ 是 $[0,\lambda]$ 上一份二次函数的 $\mathcal A_{2n}$ 变换，原像范数至多 $a_j(M)$。核为 $J_{2n}(2\sqrt{hx})$。从 Bessel 级数或实段积分式，得
$$
       \|F_j(E)\|\le \sqrt\lambda\,
           \frac{\lambda^n}{(2n)!}
                 e^{2\sqrt{\lambda|E-M|}}a_j(M) .
$$
取 $|E|\le2M,\ |z|\le2/M$，则 $|D_n(E,z)|\le(C_0 M)^n$，由递推。于是
$$
     \sup\|G_z(E)_j\|
          \le \sqrt\lambda\,e^{C_1\sqrt{\lambda M}}a_j(M)
$$
在上述双圆盘上成立，常数独立于 $j,M,\lambda$。在半径 $2M,2/M$ 的两圈作 Cauchy，故
$$
 \big\|M^{k+q-l}(w_{l,q})_j(M)\big\|
     \le 2^{-l-q}M^k\sqrt\lambda\,e^{C_1\sqrt{\lambda M}}a_j(M) .
$$
这一步按正质量逐纤维，只把 $k+q-l$ 为非负偶数的项带回物理空间。$|c_{lq}(A)|\le\|A\|_\infty$。乘 $\chi(M)$ 后 $M^k e^{C_1\sqrt{\lambda M}}|\chi(M)|$ 有界，因而各项二次范数在全部重数的直积分上绝对可和。若用 $\chi_0(\lambda M)$，该上盖至多为 $C_{k,\chi_0}\lambda^{-k}$。这证明 (2)–(4) 及所述统一性。没有在求和时对逐行输入另作长度截断。

## 固定长度窗内的稠密性问题

对于每个正紧质量带，同一 $n$ 的所有 $p$ 足以分辨 $F_j$。更具体地，如果所有 $T_{n,p}v$ 的该带限制为零，逐质量取可数交并用多项式稠密，则该带上 $|j|=n$ 两行的 $F_j$ 均为零，因其在开段上整延拓唯一。这一分离性不说明任意目标内部波已有同半径的有限自旋逼近。反演所含负质量幂不能无代价地移到真实长度窗内。

**核验范围。** 已核球面测度、递推中的虚单位、次数奇偶、角行配对及全重数绝对求和。输入保留 t16y 的实验室零角和正质量条件。未给负质量幂的局域化，也未证 Comparator C。
