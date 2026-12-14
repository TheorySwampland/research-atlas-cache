# 一枚预先固定的薄窗对每个半径都有效

在[磁薄窗](packet.md)、[射线恢复](ray.md)、[任意纵窗](pulse.md)、[削角](notch.md)、[四分之一次检验](quarter.md)、[平直零面](planar.md)及其上游候选前件下，固定题定临界自由态。正厚度始终在真实时空中读取。取任意正紧半径段 $I$，允许先只取 $I=\{1\}$。全篇只取**同一个**实非零纵窗 $\psi\in C_c^\infty(0,1/4)$。例如可预先取支在 $[1/8,3/16]$ 内的光滑概率窗。其余密度与[磁薄窗 (1)](packet.md)相同并保持固定。

## 1　一个数的取等条件

$D_r$ 是原中盘，$C_r$ 是同下顶的相切未来截锥，$N_{\lambda,L}(r)$ 为[削角稿](notch.md)的真区域。记
$$
  E_X(r,\lambda,\epsilon)
       =\sup_{L\ge2}\mathcal E_{\lambda,L}
                            (\xi_{\lambda,\epsilon}(r);r).
$$
这里的上确界也就是 $\mathcal E_{\lambda,\infty}$，令整数 $L$ 单调增加，用模图强收敛和正积分即可。具体为对第二窗扩到 $N_{\lambda,\infty}(r)$ 后与 $D_r$ 的预解差，用同一实磁波在两槽测试，按 $dp/(1+p)$ 积分。没有取未调节的单片熵。取 $0<\epsilon\le c_0\lambda^2$，$c_0$ 为充分小的固定数。

有如下互斥情形。

* 若 $X$ 为伸缩固定点，在全部 $r\in I$ 上
  $$
      E_X(r,\lambda,\epsilon)
                   \le C_{X,I}\lambda^{-1}\epsilon n_X(\epsilon).
                                                                     \tag{1}
  $$
  不要求有限平面代价。常数还可依赖预选的密度。
* 若 $X$ 非固定，取 $\lambda=\epsilon^{1/4}$，则对**所有** $r\in I$ 及所有充分小的 $\epsilon$，
  $$
             \boxed{\quad E_X(r,\epsilon^{1/4},\epsilon)
                                               \ge c_{X,I}>0.\quad} \tag{2}
  $$
  还可把 $1/4$ 换成任意固定的 $\delta_+<a<1/2$。特别，对全部实际切线都可用同一枚单位盘、同一条厚度列和同一测试，并有
  $$
       \liminf_{j\to\infty}\min\left\{1,\,
                   E_X(1,2^{-j/4},2^{-j})\right\}=0
             \quad\Longleftrightarrow\quad X\text{ 伸缩固定}.        \tag{3}
  $$
  (1) 在这里的速度至少是 $\epsilon^{3/4-\delta_+}$，指数严格大于 $1/2$。
* 若仍取非固定 $X$，改用
  $$
        \lambda_j=2^{-j},\qquad \epsilon_j=2^{-j^2},
  $$
  则对 $I$ 中几乎每个半径有
  $$
              \liminf_j E_X(r,\lambda_j,\epsilon_j)\ge c_{X,I}>0 .   \tag{4}
  $$
  这里 $I$ 非退化。给定完整中盘的两端条件量取
  $d_*=\sup_{L\in\mathbb N,L\ge2}d_\epsilon(r;\lambda,L)$。在同一半径集上，
  $$
          \epsilon_j^{-1/4} d_*(r;\lambda_j,\epsilon_j)
                                            \longrightarrow+\infty. \tag{5}
  $$
  在有有限平面代价的固定点上，(5) 左边则趋零。

本篇将[正测度下盖 (1)](rate.md)改为每个半径或几乎每个半径，代价是允许第二端在有限截止上取上确界。若要求一枚统一有限的 $L$，仍可用[四分之一次检验 (2)](quarter.md)。本篇不从 (2) 推断任意单个给定有限 $L$ 也成立。

## 2　截锥自己的推进改进

沿用[任意纵窗 (1)](pulse.md)的有限组图测试，$p=e^{2\pi\nu},\ |\nu|\le V$，并在相切标架或原标架内一致使用它们。$\xi_{\lambda,\epsilon}$ 在完整 $C_r$ 的测试中趋于射线，按[射线稿第 4 节](ray.md)，一致于 $I$。另一方面这些有限组在 $D_r$ 的同一真窗上精确为零。

写 $B=R_C(r,p)-R_{N_{\lambda,\infty}}(r,p)$。由[削角稿 (2)](notch.md)，
$$
              0\le B\le R_C(r,p)-R_C((1-A\lambda^2)r,p).
$$
两枚完整截锥只需平移和一次**纵向推进**即可互换，不需实际场的伸缩协变。在原标架 $C_r$ 的顶点为 $(-r,\mathbf0)$，截面为 $t-x<r$。把顶点移到零后，唯一长度是 $u$ 坐标中的 $2r$，用快度 $O(\lambda^2)$ 的推进改变这个数再移回即可。因此对每个 $Z$ 为有限组中任一槽的物理测试，
$$
             \|B Z\|^2\le\langle Z,B Z\rangle\le C\lambda^2.        \tag{6}
$$
最后一步把变换移给 $Z$，其物理能量和推进生成元图都有共同上盖。测试随 $r$ 作的有界平移只会多出一次平移动量。估计一致于 $\nu$。

由[磁窗 (2)](packet.md)的整窗方差，对每组测试有
$$
       \int_{-V}^V
       |\mathcal T_{C_r}(\nu;\xi_{\lambda,\epsilon})
              -\mathcal T_{N_{\lambda,\infty}(r)}
                              (\nu;\xi_{\lambda,\epsilon})|\,d\nu
            \le C\sqrt{\lambda n_X(\epsilon)} .
$$
取 $\lambda=\epsilon^{1/4}$ 即有共同小量。再按[原下盖第 3 节](rate.md)把与 $D_r$ 的预解差用正序和 Cauchy 放入 $E_X$，得到 (2)。

为证明 (4)，对 $\epsilon$ 更薄的情形重新采用[原下盖 (3)–(4)](rate.md)在 $L=\infty$ 的估计。有限组的误差最大值在 $L^2(I)$ 上至多 $C\lambda^{1/2-\gamma/s}$，某个 $\delta_+/2<\gamma<s/2$，$s<1/2$。这个估计对所有厚度共同成立，右侧的二幂级数可和，故在几乎所有 $r$ 上误差趋零。有限覆盖给完整截锥检出的共同正数，这就得到 (4)。

## 3　把极点放在一起缩小的角隙中

证明 (1)。现在 $X$ 固定，磁维数为 $d=1/2+\delta$，先取 $r=1$。令 $\theta_*=7\lambda/4$，把 $n(\theta_*)$ 转到反演极点。取 $\vartheta=\theta-\theta_*$，适当选横坐标正向，设
$$
       h=\rho-t-1,\qquad l=\rho+t-1,\qquad
       s=h l+2\rho(1-\cos\vartheta).
$$
按[反演稿 (3)](inversion.md)再作一次推进及尺度变换，得到
$$
     \bar u=\lambda^2\frac{l(2+h)}s,\qquad
     \bar v=-\frac{h(2+l)}s,\qquad
     \bar y=\lambda\frac{2\rho\sin\vartheta}s .                      \tag{7}
$$
其中反演后 $u,v,y'$ 分别乘 $\lambda^2,1,\lambda$。中盘仍变成同一个楔。第二轮廓对应[平面稿 (2)](planar.md)的 $f$，在 $\bar y=\lambda\cot(\vartheta/2)$ 处为
$$
            f(\bar y)=
               \lambda^2\csc^2(\vartheta/2)
                           (1-1/b_{\lambda,L}(\theta)).
$$
第二弧 $|\theta|\ge 2\lambda$，且 $1-1/b_{\lambda,L}\le\sin^2(\theta/2)$，所以 $0\le f\le C\lambda^2$ 一致于有限 $L$。各 $f$ 的支撑在同一紧集。两段 $\bar y$ 的极限支撑有共同正距。具体地第一弧 $|\theta|\le 3\lambda/2$ 的锥面像夹在 $-8+o(1)$ 与 $-8/13+o(1)$ 间，第二弧在 $-8/15+o(1)$ 至 $8+o(1)$ 间。

在磁体窗上用 $(\sigma,\theta/\lambda,z)$，$h=\epsilon z,\ l=2\sigma+h$。令 $\epsilon'=\epsilon/\lambda^2$。从原测试到 $(\bar u,\bar y,-\bar v/\epsilon')$ 的变换有一致的光滑上盖和逆 Jacobian 界。具体地令 $\lambda,\epsilon'\to0$，$s/\lambda^2$ 趋于 $(1+\sigma)(\theta/\lambda-7/4)^2$，三份像依次趋于
$$
       \frac{4\sigma}{(1+\sigma)(\theta/\lambda-7/4)^2},
       \qquad \frac{2}{\theta/\lambda-7/4},\qquad
       \frac{2 z}{(\theta/\lambda-7/4)^2}.
$$
取小的固定 $c_0$ 使 $\epsilon'\le c_0$，即保有共同的几何余量。磁场因子是 $(2\lambda/s)^d$，提出 $\lambda^{-d}$ 后各阶光滑界一致。因此平面稿 (1) 及对 $f$ 的一次齐次上盖给
$$
    \mathcal E_{\lambda,L}\le
       C \lambda^{-2d}\lambda^2\epsilon' n_X(\epsilon')
                   = C \lambda^{-1}\epsilon n_X(\epsilon).
$$
等号用固定端 $n_X(q)=q^{-\delta}$。上盖独立于有限 $L$，先取上确界，再由伸缩协变恢复 $r\in I$，证 (1)。固定点上幂式只用于连续极限的倍率，没有要求原格振幅趋于常数。

## 4　原始条件信息

由 (7)，两弧上的 $0<h<\epsilon$、$0<l<2(b-1)$ 的真窗均有 $0<\bar u<C,\ 0<-\bar v<C\epsilon'$。这些界对 $l$ 无上限也成立，因 $2\rho=2+h+l$。横坐标为 $\lambda\cot(\vartheta/2)(1-h l/s)$，最后一项的改变量为 $O(\epsilon')$。两窗仍有正横距。固定的一次横向仿射及同比伸缩就可将第一段送到 $|y|<1$、第二段送到 $|y|>1$，均留共同余量。再按[正厚度稿 (2)](thickness.md)以 $\sqrt{\epsilon'}$ 推进，故在 $g(X)<\infty$ 的固定端有
$$
              d_*(r;\lambda,\epsilon)
                         \le d(C\sqrt{\epsilon'},C\sqrt{\epsilon'})
                         =o(\sqrt{\epsilon'}) .
$$
右边 $d$ 是单位平面圆盘的两臂条件量。对 (4) 的序列，结论遂成立。一般实际切线上的两真窗也确实类空分开。直接将两点的负闵氏平方写成
$2\rho_1\rho_2(1-\cos(\theta_1-\theta_2))+(h_1-h_2)(l_1-l_2)$，第一项至少是 $c\lambda^2(1+l_1)(1+l_2)$，第二项的模至多 $\epsilon(l_1+l_2)$。故充分小的 $c_0$ 一致适用全部 $L$。

在 (4) 的情形，对每一档单独在有限 $L$ 上取上确界。[四分之一次检验 (1)](quarter.md)给
$$
          c_{X,I}\le C\lambda_j^{-1} n_X(\epsilon_j)
                     d_*(r;\lambda_j,\epsilon_j)
                        \log^{1+2\beta}(e/d_*(r;\lambda_j,\epsilon_j))
$$
于所有充分晚且 $d_*<1/4$ 的档，因可共同采用 $d_*$ 的误差预算。若 $d_*\le B\epsilon_j^{1/4}$ 于无穷多档，右端在这些档至多 $C_B 2^j 2^{-j^2(1/4-\delta_+)}(1+j)^{2+4\beta}$，趋于零，矛盾。这证 (5)。

(3) 用的是二阶量自身，(5) 用的是两枚薄窗给定完整盘后的条件信息。前者的固定端上盖不依赖经验测度。后者尚不能脱离有限平面代价而给所有固定点证明同样的结论。两者都尚缺排除未固定实际切线所需的反向控制。
