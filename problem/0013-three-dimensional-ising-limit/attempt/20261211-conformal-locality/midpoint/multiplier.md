# 磁 Mellin 乘子在上半平面没有零点

采用[磁质量带 (1)](mass.md)、[调和矩 (2)](harmonic.md)、02 的[磁标量支撑 (5)–(6)](../../20261211-ising-c4-02-entropy/scalar.md)、[乘子 (1)](../../20261211-ising-c4-02-entropy/loss/symbol.md)及[质量波动传播](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)。仍取[磁权稿](../light/magnet.md)的增广网。下述结论均在这些候选输入下成立，不依赖整锥模期望有限性。

## 结论

取一份磁权概率 $\mu$ 及其 $d$，令 $L=J\mathcal B^*$ 为参考长度到真实内部空间的等距嵌入。令 $m(z)$ 为其在正长度谱上的对数乘子，$z$ 在开上半平面。则
$$
 \boxed{\quad
           \inf_{\mu,d}\ \inf_{z\in K}\|m(z)\|>0
           \qquad(K\Subset\{\Im z>0\}).
       \quad}                                                       \tag{1}
$$
这里第一重下确界取固定模型的所有磁权概率及相应指数。它们的角向 Hilbert 空间不要求相同。若该概率支撑有未按 $d$ 伸缩的切线，则对全部实 $\xi$，
$$
                          0<D(\xi)<1 .                              \tag{2}
$$
上界在任意实紧段上有与概率和指数无关的正余量。此处未给大实频率或 $z=iN,\ N\to\infty$ 的统一正余量。

## 零点沿虚轴向上传播

令 $p=-1/2+iz$，$\Re p<-1/2$。按 02 乘子稿，在 $R$ 为参考长度，$\Lambda$ 为真实长度时，
$$
   \big\|\mathbf1_{\Lambda>1}L[\mathbf1_{R>1}R^p]\big\|
                             =\frac{\|m(z)\|}{\sqrt{2\Im z}} .       \tag{3}
$$
这是将对数长度波 $e^{izx}$ 换回 $dR$ 的平方范数。取固定光滑实截断 $\chi$，$R\le1/2$ 时为零，$R\ge1$ 时为一。由单向支撑，(3) 中 $\mathbf1_{R>1}$ 可换成 $\chi$。

记 $j=d-1$，在参考长度侧的质量平方为
$$
        B_0=\mathcal B M^2\mathcal B^*
                  =-\partial_R^2+j(j-1)/R^2
$$
作用于内点光滑窗。由[参考 Gaussian](../../20261211-ising-c4-02-entropy/scalar.md#参考磁波)和分部积分即可核对，或用 02 [质量局域](../../20261211-ising-c4-02-entropy/loss/front.md#缩放极限)。$\chi R^p$ 属于 $B_0$ 的任意整数次幂域，因可先作平滑大半径截断，函数和所有所需导数均在无穷远平方可积。并且
$$
       B_0(\chi R^p)=
             [j(j-1)-p(p-1)]\chi R^{p-2}+\text{支在 }[1/2,1]\text{ 的项}.
                                                                    \tag{4}
$$
方括号不为零，因为两个根 $j,1-j$ 的实部都严格大于 $-1/2$。

若 $m(z)=0$，令 $u=L(\chi R^p)$，则 $\mathbf1_{\Lambda>1}u=0$。由质量波动传播，$\cos(tM)u$ 支在 $\Lambda\le1+|t|$，在二次空间求二阶差商得到 $M^2u$ 仍支在 $\Lambda\le1$。由交织 $M^2L=LB_0$，(4) 及单向支撑，得到 $m(z+2i)=0$。重复此步，全部 $R^{p-2n}\mathbf1_{R>1}$ 的像都支在 $\Lambda\le1$。这些输入张成 $L^2((1,\infty),dR)$ 的稠密子空间。确实以 $R^{-2}$ 为变量，就是对 $|R^p|^2dR$ 的有限推前测度作多项式逼近。

因此 $L$ 的全像支在 $\Lambda\le1$。由伸缩交织，它只能支在 $\Lambda=0$。特别 $J[M^{d-1} e^{-M^2}]$ 的长度为零。按[磁质量规范](../light/scalar.md)拆回纤维，除去固定的正常数后这正是各枚 $J_X e^{-M^2}$ 的直积分。可先对光滑紧支质量带在共同点波上取质量谱乘法，去掉共同的外变量后得到这一识别，再用质量平方范数逼近。按[磁质量带末节](mass.md#单个快速衰减磁向量)，几乎每枚都不可能为零长度。这证明逐份概率下的无零点。

## 调和矩的严格上界

先计算 $D$ 在整个实轴取一时[磁权公式 (1)](../light/magnet.md)的值。Beta 积分把 $\Gamma(a+iu)\Gamma(a-iu)/\Gamma(2a)$ 写成 $(2\cosh(x/2))^{-2a}$ 的 Fourier 变换。取 $a=(1+\delta)/2$，代回得
$$
     P_{\rm max}(w)=\delta\,w(1-w),\qquad
     A_{j,{\rm max}}=2\delta\,\mathrm B(j+1,j+1).
$$
下标 $\mathrm{max}$ 只表示所比较的最大调和矩，未给出 $P$ 的逐点大小关系。因 $D(\xi)=1-\|m(\xi+i)\|^2$，由无零点可知 $D<1$ 处处成立。[调和矩 (2)](harmonic.md)中权严格正，所以
$$
     0\le A_j< 2\delta\,\mathrm B(j+1,j+1)\qquad(j\ge1).             \tag{5}
$$
特别 $A_1<\delta/3$。另一方面，若某个实频 $D=0$，则 $m$ 为解析收缩且在上半平面内部达到范数一。取该点的单位向量作标量配对，用最大模原理得到 $m$ 是固定单位向量。因此 $D$ 恒为零，从[磁权判据](../light/magnet.md#单向支撑与涂抹)即得支撑上的尺度律，证明 (2)。

## 统一性

所用磁权对 $(\mu,d)$ 是紧族。确实实际切线集紧，$\alpha\le d\le\beta$，且磁权条件对每个固定倍率与连续标签都是闭的。[分离核连续性](../trace/compact.md#连续性)与[调和矩](harmonic.md)的端点、远尾一致界使 $X\mapsto I_{1,X}(1)$ 连续。因此 (5) 在 $j=1$ 的严格上界已有一致正余量。

设 (1) 失效，取 $\mu_n,d_n$ 和紧集中的 $z_n\to z$，$\|m_n(z_n)\|\to0$。由有界解析族在紧段的一致导数上盖，$\|m_n(z)\|\to0$。固定 $p=-1/2+iz$，记 $u_n=L_n(\chi R^p)$。由 (3)，$\|\mathbf1_{\Lambda_n>1}u_n\|\to0$。又 $\|M_n^4u_n\|$ 一致有界，由 (4) 的参考作用连续两次及 $\alpha\le d_n\le\beta$ 即得。对 $0<t<\epsilon$，传播与二阶差商给
$$
 \|\mathbf1_{\Lambda_n>1+\epsilon} M_n^2 u_n\|
    \le 4t^{-2}\|\mathbf1_{\Lambda_n>1}u_n\|+C t^2 .
$$
确实 $2(I-\cos(tM_n))/t^2$ 作用在低长度部分后不能超出 $1+\epsilon$，而全向量上的 Taylor 余项由四阶范数上盖。先送 $n$，再送 $t$，得左端趋零。此处 $1+\epsilon$ 固定即可，因 (3) 在任意门槛 $b>1$ 的右端只多因子 $b^{-\Im z}$。由 (4) 非零系数有一致下界，得 $\|m_n(z+2i)\|\to0$。重复任意固定步数和同一稠密性论证，对每个固定 $F\in L^2(dR)$，
$$
                   \|\mathbf1_{\Lambda_n>1}L_n F\|\longrightarrow0 .
$$
特别对 (3) 中的任意指数成立，故 $D_n(\xi)\to1$ 逐实频成立。取 $d_n$ 的收敛子列，在[调和矩 (2)](harmonic.md)以 $j=1$ 代入，由 Gamma 指数上盖和支配收敛得到 $\delta_n/3-A_{1,n}\to0$，矛盾。这证明 (1)。

## 全部次数的一致余量

写 $B_j=\mathrm B(j+1,j+1)$。实际上存在模型常数 $c>0$ 使
$$
       c A_1\le \frac{A_j}{B_j}\le 2\delta-c
                         \qquad(j\ge1).
                                                                    \tag{6}
$$
确实[调和矩 (2)](harmonic.md)中除以 $B_j$ 后的正权不小于 $j=1$ 权的一个统一正倍数。记该页的 $\nu=(1-\delta)/2$，$m=j-1+\nu$，则
$$
   \frac{|\Gamma(m+i\xi/2)|^2}{\Gamma(m)^2}
      \ge\frac{|\Gamma(\nu+i\xi/2)|^2}{\Gamma(\nu)^2}.
$$
这是逐个 Gamma 递推。余下系数 $j/(2m+1)$ 和 $(2j-1)/(4m)$ 均与一可比，$\mathrm B(m,m)/B_j$ 亦然，由 Stirling 或 Beta 积分直接得到。常数均对所用 $d$ 紧段一致。分别在 $D$ 及 $1-D$ 上用此比较，结合 $j=1$ 的严格余量便得 (6)。

由[剪切 (2)](shear.md)，特别有
$$
    \frac16+c'\le r^{2d-2}
            \int d\mu(X)\int_{\mathbb R}t^2 S_X(t;r)\,dt
                \le \frac d3 .
$$
需要的是上端取等，目前仅将下端的等号排除。由[调和矩稿末段](harmonic.md#取符号)的中点极限，$-P''(1/2)$ 也严格低于 $2\delta$，有一致余量。
