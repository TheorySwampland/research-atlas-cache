# 每条内紧波共用一个周期极点

ising-max-10，Lacia。固定一份题定实际切线的磁权，$n<\infty$。采用[有理投影 (1)](../orbit/module.md)、[有限标签 (1)–(3)](../orbit/frontier.md)（b2ddc683）、[预解秩 (1)–(3)](../orbit/inverse.md)（84790092）、[约化稿 (2)](reduce.md)（a2d7d49e）、02 [参考磁波 (3)](../../20261211-ising-c4-02-entropy/scalar.md)（blob fc5bd990）及其列出的候选前提。保留 $H=M^2$，$x=\log\Lambda$，$\ell=\log m$。下文复参量 $z$ 对应 $x$ 的 Fourier 变换，核 $e^{-izx}$，实频记 $t$。

## 一个计数

$P(z)$ 是最小有理投影，$V_\infty=\operatorname{ran}P_\infty$，$r=\dim V_\infty$。$Y$ 为包含 $\mathcal L=WP(p)L^2(dx;V)$ 的最小常质量标签空间，$p=-i\partial_x$。$k$ 为预解秩稿中 $Q(X)^{-1}v$ 的系数秩，$X=e^{\pi z}$。则
$$
       \boxed{\quad k\le r\le \dim Y\le 2r-k,\qquad
                       r\le n .\quad}                              \tag{1}
$$
更精确地，有两个互为物理共轭的 $r$ 维子空间 $Y_\pm$，$Y=Y_++Y_-$，存在 $k$ 维保实标签空间 $Y_c$ 满足
$$
           Y_c\subset Y_+\cap Y_- ,\qquad
          L^2(dm;Y_c)\subset\mathcal L,\qquad e\in Y_c .            \tag{2}
$$
这里 $e$ 是实单位磁标签。几何伸缩平凡化和两处实正交基同有限标签稿。未要求 $\mathcal L$ 约化 $H$。

## 从内紧函数到上半平面的全纯矩阵

记从质量波正交投到 $\mathcal L$ 再施 $W^*$ 的算子为 $\mathcal U$。两端分别用 $d\ell,dx$。因伸缩相反，
$$
   \widehat{\mathcal U f}(t)=U(t)\widehat f(-t),\qquad
       U(t)U(t)^*=P(t),\qquad U(-t)=\overline{U(t)} .
$$
输入只需 $Y$，外部正交补为零。记 $q$ 为清除 $P$ 分母的偶实多项式，实轴无根。$G$ 为有限标签稿 (2) 中的实分布核，从 $W(qP)(p)$ 的内紧输入到质量表示。取实基并以转置反向读核，得到
$$
        N(t)=\widehat G(t)^\top=q(t)U(t).
$$
两份核都是 $x+\ell$ 的函数，转置不取频率反号。

$N(z)$ 在 $\Im z\ge0$ 全纯且在各固定有限高度带有多项式上盖。负无穷端用有限标签稿 (3) 即有指数余量。确切地说，若 $G$ 自身有实部非正的首段，选紧窗在相应有限个复频率的 Fourier 值非零，卷积后仍有同段，违反所得质量波的平方可积性。

正无穷端可由内紧微分式的任意次迭代直接证明。对支在 $[-1,1]$ 的测试 $b$，每个 $j\ge0$ 有
$$
  \left\| e^{2j\ell}\int G(\ell+x)b(x)\,dx\right\|_2
                  \le C_j \|b\|_{H^{2j+\deg(qP)}} .
$$
因为这正是对对应内紧波作 $H^j$，微分式支撑不扩大。对支于 $[l-1,l+1]$ 的测试 $\varphi$，$l\ge1$，取 $b(x)=\varphi(l+x)$。以 $\ell=l$ 求值，先在 $[l-1,l+1]$ 上作一次 Sobolev 控制，$\ell$ 导数可交给 $b$，得到
$$
         \|\langle G,\varphi\rangle\|\le C'_j e^{-2jl}
                       \|\varphi\|_{H^{2j+1+\deg(qP)}} .
$$
这说明对 $G$ 的 Fourier 变换可移到任意正高度，按单位段分割可得所述增长界。只用了分布上盖，并未假设质量一的本征函数逐点快降。

于是 $U(z)=N(z)/q(z)$ 在上半平面至多有有限个极点。对有限标签稿 (2) 作 Fourier 变换，得
$$
       q(z+2i)R(z)N(z)=q(z)N(z+2i),\qquad
          U(z+2i)=R(z)U(z),\qquad R(z)=P_0(z+i).
$$
$e^{2x}$ 一侧读的是 $q(p-2i)$ 在 $z+2i$ 处的值。这里给第二式只作亚纯消去。

## 只剩一列极点

令
$$
   c(z)=2^{-iz}
       \frac{\Gamma((\delta-iz)/2)}{\Gamma((\delta+iz)/2)},\qquad
   \alpha=e^{i\pi\delta},\qquad
   F(z)=\Psi(z)U(z)/c(z).
$$
$c$ 是 02 参考磁波的对数 Fourier 乘子，对 (3) 两侧分别作 Gamma 积分即可。特别 $U(t)e=c(t)m(t)$，这里 $m(t)$ 是共同磁角列，$F(t)e=v$。由
$c(z+2i)=((z+i)^2+\nu^2)c(z)$ 与预解秩稿 (3)，$F$ 为 $2i$ 周期。其像在 $V_\infty$，用 $P U=U$ 和约化稿 (2)。

$\Psi$ 在上半平面全纯有界，$c$ 的上半平面零仅为 $i(\delta+2j)$ 且均简单。把任意一点向上平移足够多次使之高于 $q$ 的全部根，故按周期延拓的 $F$ 在 $X\in\mathbb C^\times$ 上至多有 $\alpha$ 一个简单极点。固定一个完整周期带，$\Re z\to\pm\infty$ 时 $c^{-1}$ 只付多项式增长，由固定实部带的 Gamma 比值估计即可。前节同样给多项式增长，故 $X=0,\infty$ 的增长至多为对数的固定次幂，均可去。结论为
$$
   \boxed{\qquad F(z)=\frac{X F_+-\alpha F_-}{X-\alpha},
             \qquad F_-=\overline{F_+},\qquad F_\pm e=v .\qquad}   \tag{3}
$$
共轭由 $z\mapsto-\bar z$ 的实性得到。$F_\pm$ 是从 $Y$ 到 $V_\infty$ 的常矩阵。

## 比较两个端点

以下 $Q(X)$ 限在 $V_\infty$ 上。约化稿 (2) 已知它与 $P_\infty$ 对易，$Q^{-1}v$ 未改变，且 $C_0$ 亦与 $P_\infty$ 对易。对实 $t$，由 $\Psi(t)P(t)=P_\infty\Psi(t)$、$U(t)U(t)^*=P(t)$ 和 $|c(t)|=1$，
$$
   F(t)F(t)^*=Q(X)/D(X),\qquad
         F_\pm F_\pm^*=e^{\pm\pi C_0}|_{V_\infty},\qquad
     D(X)=X+X^{-1}-2\cos(\pi\delta).
$$
因此 $D_\pm=F_\pm^*$ 是单射，令 $Y_\pm=D_\pm V_\infty$。实轴上除有限点外 $\Psi(t)$ 可逆，因在两端可逆且在任一有限实段全纯。故
$$
    \operatorname{ran} U(t)^*
       =\operatorname{ran}F(t)^*
       =(X D_+-\bar\alpha D_-)V_\infty                               \tag{4}
$$
几乎处处成立。由 $Y$ 最小与首尾两项张成，$Y=Y_++Y_-$。

$e$ 属于 (4) 的像，因为全部共同磁波属于 $\mathcal L$。记 $u(X)=Q(X)^{-1}v$。由 $F(t)e=v$，
$$
        e=F(t)^* D(X)u(X)
          =\frac{X-\alpha}{X}(X D_+-\bar\alpha D_-)u(X).              \tag{5}
$$
令 $X\to\infty,0$，得
$$
               e=D_+ e^{-\pi C_0} v=D_- e^{\pi C_0}v .
$$
设 $V_c$ 是 $u(X)$ 的张成，两端极限给 $e^{\mp\pi C_0}v\in V_c$。故 $e\in D_+ V_c\cap D_- V_c$。回到 (5)，每个 $D_+u(X)$ 落在 $D_- V_c$，反向同样成立。于是
$$
                     Y_c=D_+ V_c=D_- V_c .
$$
$V_c$ 保实，由 $Q(X)$ 的共轭等于 $Q(1/X)$ 即知，故 $Y_c$ 也保实。$(X D_+-\bar\alpha D_-)V_c$ 在一般 $X$ 有维数 $k$，且包含在 $Y_c$，故几乎处处为 $Y_c$。依 (4)，以该常空间作输入的全部质量波在 $\mathcal L$。得 (2)，相交维数给 (1)。

本页只把 $Y_c$ 的质量波放入 $\mathcal L$，尚不能把任意真长度乘子也作用在这份常标签上。也未从 $Y_c$ 保实推出它在整锥剩余模酉下不变。
