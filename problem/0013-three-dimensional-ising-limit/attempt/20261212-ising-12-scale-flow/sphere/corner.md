# 两个角参数同时靠边时的磁质量

Lacia，ising-12。固定三维最近邻单位键、精确临界、零场、无限体积自由态的任一实际磁切线 $X$。在同一枚切线中取半径 $R\to\infty$。采用[双圆盘延拓](../spin.md#两变量延拓)、[同向截锥因子 (1)–(5)](../strip.md)、[角谱 (1)–(5)](../packet.md)、[整锥标准质量极限 (3)](../cone/edge.md#全核)和各自候选前件。下文明确区分无条件的两侧上、下盖和**另假设**角谱下端在复窗上取等的推论。

## 单个参数先靠边

用 $D_R$ 表以 $(R,0)$ 为心、半径 $R$ 的盘。$b_R(p,q)$ 为物理四分之一次幂向量在相对圆心的
$$
        (x,y)=(-R(p+q)/2,-iR(p-q)/2),\qquad |p|,|q|<1
$$
处的延拓。记 $N_R(p,q)=\|b_R(p,q)\|^2$。对固定 $|q|<1$、$\Re t>0$，写 $p=1-t/R^2$。取光向动量 $u>0$，内部热向量 $u_z=J[e^{-M^2/(4z)}]$，$\Re z>0$，$\kappa=\Lambda^2$，置
$$
   E(t,q)=\frac{2\sqrt\pi}{\sqrt{1-|q|^2}}
       \int_0^\infty e^{-2u\Re t}
                   \|e^{u\kappa/2}u_{u/(1-q)}\|^2\frac{du}{\sqrt u}.
$$
有
$$
       \liminf_R N_R(1-t/R^2,q)\ge E(t,q).                         \tag{1}
$$
实际上它保持有限表的 Gram 序。按[角谱稿 (4)](../packet.md#用零平方的空间方向移动)与条带收缩，中间映到楔四分之一次幂后施横向推进，得到与 $R$ 无关的磁波 $\eta(t,q)=\Psi(i(1-q),it,0)$。在光向适配标架上该波为
$$
       \sqrt{2u/(1-q)}\,e^{-tu-uY^2/(1-q)}u_{u/(1-q)},
            \qquad du\,dY/u .
$$
故 (1) 是将 $e^{Q_y/2}$ 作用于该波，$Q_y=u(Y^2+\kappa)$，再对 $Y$ 求 Gaussian 积分。双圆盘上盖给固定参数的有界性。$2\Re(1/(1-q))-1=(1-|q|^2)/|1-q|^2$ 正，内部指数有严格余量。

下文称 (1) 为等式时，是指整个 $R$ 极限等于右边，且允许下面用到的每个固定 $q,t$。同样可只沿一条共同的半径子列。仅在 $q=0$ 处的标量测度相等并不直接给出这个前提。

## 相同方向的无条件极限

固定 $\Re z,\Re w>0$，取
$$
          p=1-\frac{z}{R^2\epsilon},\qquad q=1-\epsilon w ,
                             \quad \epsilon>0 .
$$
只要 $\epsilon\to0$ 且 $R^2\epsilon\to\infty$，就有
$$
      \boxed{\quad N_R(p,q)\longrightarrow
                    K_X(2\sqrt{\Re z\,\Re w}).\quad}                \tag{2}
$$
此处不用 (1) 的等号。下盖只用切楔。送到楔的普通磁波的光坐标是 $iR(1-q),iR(1-p)$。再以 $R\epsilon$ 为推进倍率，得到固定的 $\Psi(iw,iz,0)$，故右边是任意 $R$ 的下盖，也是有限表的 Gram 下盖。

对上盖，双圆盘延拓的两边 Poisson 公式给
$$
    \log N_R(p,q)\le
      \int_0^{2\pi}\log K_X\left(
         \frac{2R |\sin\theta|\sqrt{(1-|p|^2)(1-|q|^2)}}
                   {|1-e^{2i\theta}pq|}\right)\frac{d\theta}{2\pi}.
                                                                    \tag{3}
$$
下边用反射参数 $(\bar q,\bar p)$ 和 $\theta\mapsto-\theta$ 合并。被积式中的距离趋于 $2\sqrt{\Re z\,\Re w}$ 几乎处处。由滑动幂，除常数外只需控制 $\log|\sin\theta|$ 与 $\log|1-e^{2i\theta}pq|$。后者在 $|pq|\ge1/2$ 时负部由一份平移的 $|\log|\sin\theta||$ 加常数上盖，故一致可积，证 (2)。同理有内紧参数的共同界。

令 $x=(z,w),x'=(z',w')$。Gram 极限为
$$
         K_X\big(\sqrt{(\bar z+z')(\bar w+w')}\big),                 \tag{4}
$$
根取实部正的分支。确实与楔的差为半正定，(2) 使每个对角误差趋零。允许一个有限表中放不同的 $\epsilon_j$，此时比较前用同一份楔，(4) 的两括号改为
$\bar z/\epsilon+z'/\epsilon'$ 和 $\epsilon\bar w+\epsilon' w'$。若两宽度之比趋零或无穷，跨表内积趋零，因括号乘积的主项为两个右半面量之积乘趋于无穷的正实数，平方根实部趋于无穷。

## 不同方向的迭代极限

现在固定 $0<\alpha<2\pi$，改取
$$
        p=1-z/(R^2\epsilon),\qquad
        q=e^{i\alpha}(1-\epsilon w),\qquad
        \vartheta=\pi-\alpha/2 .
$$
记 $a(x+i\vartheta)$ 为[标准磁质量条带振幅](../cone/edge.md#全核)，非标准情形允许它恒为零。定义
$$
    K_\vartheta(r)=\frac{2\pi}{r}\int_0^\infty
         e^{-mr}\|a(\log m+i\vartheta)\|^2\,\frac{dm}{m},\qquad
                  \Re r>0 .
$$
先令 $R\to\infty$，后送 $\epsilon\downarrow0$。有
$$
 \boxed{\begin{aligned}
  \liminf_{\epsilon\downarrow0}\liminf_R N_R(p,q)
      &\ge K_\vartheta(2\sqrt{\Re z\,\Re w}),\\
  \limsup_{\epsilon\downarrow0}\limsup_R N_R(p,q)
      &\le\exp\int_0^\pi
       \log K_X\!\left(2\sqrt{\Re z\,\Re w}
            \frac{ |\sin\theta|}{|\sin(\theta+\alpha/2)|}\right)
                                      \frac{d\theta}{\pi}.
 \end{aligned}}                                                     \tag{5}
$$
若 (1) 处处取等，则第一行即为二次极限，有限表的极限核等于 (4) 换成 $K_\vartheta$。这个结果把同一个盘内的复方向夹角送到真实整锥磁质量的不同虚层。

上盖仍由 (3) 和相同的一致可积性。为证下盖，在 $E(z/\epsilon,q)$ 中置 $u=\epsilon v$，并写
$$
     b=u/(1-q),\qquad s=\Re b-u/2
              =\frac{u(1-|q|^2)}{2|1-q|^2},\qquad
                      Z=i(b-s)/\sqrt s.
$$
每个固定 $v>0$ 都有
$$
    s\sim\epsilon^2 v\Re w/|1-e^{i\alpha}|^2,\qquad
                 Z\to\sqrt{v/\Re w}\,e^{i\vartheta}.
$$
按[临界边 (3)](../cone/edge.md#全核)，
$$
    \|e^{u\kappa/2}u_b\|^2
       =\|e^{(b-s)\kappa}u_b\|^2
       \longrightarrow
       \int_0^\infty e^{-r^2/2}
            \|a(\log(r\sqrt{v/\Re w})+i\vartheta)\|^2\frac{dr}{r}.
$$
指数的虚部只差一枚酉。又 $|Z|^2+s\asymp v$，外函数的 Poisson 积分与[共同滑动幂 (3)](../cone/fiber.md#固定一个动量的收缩)给
$$
           \|e^{(b-s)\kappa}u_b\|^2
                \le |O_s(Z)|^2\le C(v^{\delta_-}+v^{\delta_+}).
$$
具体地，实边 $|O_s(x)|^2=g(s+x^2)$，以 $x=\Re Z+(\Im Z)t$ 代入，按 $dt/[\pi(1+t^2)]$ 取几何平均，$s+x^2\le C v(1+t^2)$ 即够。$e^{-2v\Re z}$ 使全积分可支配。令 $m=r\sqrt{v/\Re w}$，则
$$
   \sqrt{\frac{2\pi}{\Re w}}
      \int_0^\infty
            \exp[-2v\Re z-m^2\Re w/(2v)]\frac{dv}{\sqrt v}
           =\frac{\pi}{\sqrt{\Re z\,\Re w}}e^{-2m\sqrt{\Re z\,\Re w}} .
$$
得 $E(z/\epsilon,q)$ 自身趋向 (5) 下端。对 $z,w$ 在右半面内紧时上盖局部一致，故全纯、反全纯延拓的 Gram 核由对角唯一确定，按正规族取得 (4) 的相同替换。这同时给 (1) 不取等时的有限表下盖。由正实 $r$ 的可积公式，$K_\vartheta$ 在右半面确实全纯。

## 边界的差别

(2) 取的是全磁质量，(5) 下端只用标准部分。如果先得到 (1) 的复窗等号，再能在 (5) 的极限上证明角度回到零时与 (2) 连续，即须无非标准磁质量。事实上 $\vartheta\uparrow\pi$ 时振幅在每个实对数质量紧段按二次距离趋于上边界，范数平方给标准质量。尾部可用上文高斯积分中的共同幂上盖及条带振幅的 Poisson 估计，详见下文的尾部说明。这里尚未从有限盘的角向连续性推出两次取限后的角连续性。

为核对尾部，记 $d\rho_{\rm s}(m)=\|a(\log m)\|^2dm/m$。以条带的两侧 Poisson 概率对数估计再用 Jensen，$\|a(x+i\vartheta)\|^2$ 至多是两边相同密度 $\|a(x)\|^2$ 的卷积平均。在 $\vartheta$ 近 $\pi$ 的一侧，平移量 $l$ 超过一时概率密度 $\le C e^{-|l|}$。令测试为 $e^{-r e^x}$，$r>0$ 固定。平移该测试后对标准质量的积分由全磁质量上盖为 $C_r(e^{2\delta_-|l|}+e^{2\delta_+|l|})$，故大平移尾一致小。在有界平移上，正、负质量尾由全磁质量及固定两端截断一致消去。这给 $K_\vartheta(r)\to(2\pi/r)\int e^{-rm}d\rho_{\rm s}(m)$。尚不能由标准磁质量非零推出整场固定。
