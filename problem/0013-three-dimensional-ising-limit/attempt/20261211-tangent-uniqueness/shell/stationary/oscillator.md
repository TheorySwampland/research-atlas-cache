# 光向谱底和真实磁二点的严格比较

沿用[加动量的二次位置算子 (1)](wind.md)、[双楔同时逼近 (1)–(3)](joint.md)、t16w [单磁质量与长度支撑 (1)–(3)][scalar]、[真实单线段 (1)][line]、[中点上盖 (1)、(5)–(6)][upper]及各自候选前提。固定一条实际切线 $X$，不要求二点纯幂、首谱恒定、首态推进等号或整场尺度律。取 $K(1)=1$，$K=K_X$ 为磁二点。$P_X(R,1/2)$ 是 t16w 端点取零的双原函数在中点的值，$P$ 单独出现时表示一根水平动量。

## 两个下确界

在去真空空间取
$$
     c_0(X)=\limsup_{r\to\infty} e_X(r,r)
        =\limsup_{r\to\infty}\inf_{\|\psi\|=1}
                   \frac{ C[\psi]+2r^2(A-P)[\psi]}r ,
       \qquad c(X)=\inf\operatorname{spec}(Q+2a) .
$$
光坐标为 $A=(b+a)/\sqrt2,\ P=(b-a)/\sqrt2,\ 2ab=M^2+k^2$，$Q=b(Y^2+\Lambda^2)$，$Y=i\partial_k$。$C$ 是真面二次位置能量。右式按闭型取和。记
$$
       d_X(R)=-R K'(R)/K(R),\qquad
       k_*(l)=2/\sqrt{e^{2l}-1}\quad(l>0).
$$
$\nu(X)>1/2$ 为 t16w [中点判据 (2)][middle]的根，即
$$
           \pi=\int_0^\infty k_*(l)e^{-2\nu(X)l} K(e^{-l})\,dl .
$$

对任意 $R>0$，
$$
 \boxed{\begin{aligned}
     1\le c_0(X)\le c(X)
           &= 1+2\inf_{\|F\|_{\mathcal K}=1}
                                 \|MF\|\,\|\Lambda F\|,\\
     c(X)&\le d_X(R)-4P_X(R,1/2)/K(R),\\
     c(X)&\le 2\nu(X_{[R]}).
 \end{aligned}}                                                     \tag{1}
$$
$F$ 限于两内部算子的共同域，$X_{[R]}$ 以 $R$ 作长度单位并将轴距一的二点重定为一。末行在**非固定切线上对每个有限的 $R>0$ 严格**。所以只需在每条实际切线上分别找到一个 $R>0$ 使 $c_0(X)\ge2\nu(X_{[R]})$，即可经[固定点选择][select]得到完整 C。这一下盖尚未获得。若只检验内部不确定度 $c(X)\ge2\nu(X_{[R]})$ 也充分。未断言此充分条件必要。

实际上末两行可将 $c(X)$ 换成只限单磁 Gaussian 的较大数
$$
   c_{\mathrm G}(X)
     =1+\inf_{t>0}
          \frac{t\|M I f_{t/2}\|^2+t^{-1}\|\Lambda I f_{t/2}\|^2}
                    {\|f_{t/2}\|^2_{L^2(\rho)}} ,
             \qquad f_z(m)=e^{-z m^2},                              \tag{2}
$$
其中 $I$ 为单磁等距嵌入。末节进一步用一份正的 $t$ 平均代替下确界。所有这些量和 $\lambda_r$ 分开，未使用它们相等。

## 从真面到光向

取 $r=1/(\sqrt2\epsilon)$，$U_\epsilon=e^{i\eta J}$，$\epsilon=e^{-\eta}$。则型变换给
$$
      r^{-1} U_\epsilon [C+2r^2(A-P)] U_\epsilon^*
                      = C_\epsilon+2a .
$$
确实 $U_\epsilon (A-P) U_\epsilon^*=\sqrt2\epsilon a$。下半连续包络不改下确界。用[共同图 (3)](joint.md)的恢复列即得 $c_0\le c$，没有将弱收敛的单位列当作保持范数。首个下盖用[加动量恒等式 (1)](wind.md)。

在外测度 $db\,dk/b$ 下，固定 $b$ 时右端极限型 $Q+2a$ 分为
$$
                  -b\partial_k^2+k^2/b,\qquad
                      b\Lambda^2+M^2/b .
$$
第一份底为一，由 $\|\sqrt b\,\partial_k\psi+k\psi/\sqrt b\|^2$ 展开，Gaussian $e^{-k^2/(2b)}$ 取等。第二份对所有 $b$ 的底取下确界，先固定单位 $F$，再优化 $b$ 得 $2\|MF\|\|\Lambda F\|$。固定的任一 $b_0>0$ 可在 $b$ 上取集中于该处的紧支光滑窗，同乘横向 Gaussian 和任意固定共同域的 $F$，按连续性得到反向。因此 (1) 首行成立。特别 $c\le c_{\mathrm G}$。

## 一枚磁点试探的精确商

写 $H(t)=\int e^{-tm^2}d\rho(m)$，$K(R)=(2\pi/R)\int e^{-Rm}d\rho(m)$。取光面磁波
$$
       z_R(b,k)=e^{-R^2 b/8-k^2/(2b)} I f_{1/(2b)} .
$$
这是 $e^{-a-(R^2/8)b}\xi(0)$。按[单磁质量 (1)–(3)][scalar]在上述型域内。它满足
$$
 \boxed{\qquad
       \|z_R\|^2=K(R),\qquad
       (Q+2a)[z_R]=-R K'(R)-4P_X(R,1/2) .
 \qquad}                                                           \tag{3}
$$
先积 $k$ 得
$$
     K(R)=\sqrt\pi\int_0^\infty b^{-1/2}e^{-R^2 b/4}H(1/b)\,db .
$$
这是普通 Gaussian 积分，也可用 $z_R$ 的时间型长度 $R/2$。横向振子给同一范数平方。将 $\|\Lambda I f_{1/(2b)}\|^2$ 暂换为 $\|f'_{1/(2b)}\|^2$，撇号对此函数表示质量导数，此时两份内部项之和为
$$
      -2\sqrt\pi\int_0^\infty b^{-3/2}e^{-R^2b/4} H'(1/b)\,db
                         = -R K'(R)-K(R).
$$
等式可逐质量用 $\int b^{-3/2} e^{-R^2b/4-m^2/b}db=\sqrt\pi\, e^{-Rm}/m$ 核对。$m=0$ 无原子。参考减真实的代价是
$$
       \sqrt\pi\int_0^\infty b^{1/2} e^{-R^2 b/4}
                    D_X(1/(2b),1/(2b))\,db =4P_X(R,1/2).
$$
最后用 $b=4l$ 代入[单线段 (1)][line]。全部换序由磁质量和长度上盖足够，亦可先积两份非负项再相减。证得 (3)。其 Rayleigh 商就是 (2) 中 $t=1/b$ 的正平均，权为上式给 $K(R)$ 的被积式除以 $K(R)$。

## 过去尺度的反演

置 $x=\log R,\ F_D(x)=e^{2Dx}K(e^x)$，$D>1/2$。定义
$$
       Z_D(x)=\frac1\pi\int_0^\infty k_*(l)F_D(x-l)\,dl,\qquad
       W(R)=d_X(R)-4P_X(R,1/2)/K(R) .
$$
由[中点正余量 (1)][upper]有恒等式
$$
          Z_D'(x)=(2D-W(e^x))F_D(x)
                           -4 e^{2Dx}\mathcal R_D(X,x).              \tag{4}
$$
余量非负，在非固定切线上严格正。可取任意 $1<c_*\le\inf_R W(R)$，令 $D=c_*/2$，则 $Z_D'\le0$，非固定时严格负。若 $\inf_R W(R)=1$，与 $2\nu$ 的严格比较已经成立。其余情形可取 $c_*=\inf_R W(R)$。

还须比较 $Z_D$ 本身与 $F_D$。令 $j(l)=e^{-l}k_*(l)$，卷积限正半轴。直接有
$$
       (j*k_*)(l)=2\pi e^{-l},\qquad \int_0^\infty j(l)\,dl=2 .
$$
例如对 $k_*$ 取 Laplace 变换得 $\sqrt\pi\Gamma((s+1)/2)/\Gamma((s+2)/2)$，乘以移一后的变换即可。由滑动幂，向过去的增长率至多 $2\beta-2D<1$，导数同阶。因而卷积及其一次导数绝对可积。对 $j*Z_D=2 e^{-\,\cdot\,}*F_D$ 求导后加回自身，得到
$$
 \boxed{\qquad
        F_D(x)-Z_D(x)=
        \tfrac12\int_0^\infty
          \left[j(l)-\int_l^\infty j(s)\,ds\right] Z_D'(x-l)\,dl .
        \qquad}                                                     \tag{5}
$$
确实把 $Z_D(x-l)-Z_D(x)$ 展成 $- \int_0^l Z_D'(x-s)ds$ 即得。由于
$j(l)=2e^{-2l}(1-e^{-2l})^{-1/2}$，方括号至少为 $j(l)/2$。故 $F_D\le Z_D$，非固定时处处严格。两边除以 $F_D(x)>0$，按根 $\nu(X_{[R]})$ 的定义及严格单调性，得到
$$
            c_0(X)\le c(X)\le c_{\mathrm G}(X)
                       \le\inf_{u>0} W(u)\le 2\nu(X_{[R]}),
             \qquad R>0 .                                          \tag{6}
$$
末个不等号在非固定切线上严格。这一步不必对轨道上的非固定集取有限不变概率，也没有把严格不等号传至 $R\to0$ 或 $R\to\infty$ 的极限。

## 一枚位置的加权读数

由 (4)、(5) 还可以只用一份预定平均。记
$$
       h(l)=j(l)-\int_l^\infty j(s)\,ds,\qquad
                  D=\nu(X_{[R]}),\quad x=\log R .
$$
这时 $F_D(x)=Z_D(x)$，所以
$$
      \int_0^\infty h(l) F_D(x-l)
                [2D-W(e^{x-l})]\,dl
            =4\int_0^\infty h(l)e^{2D(x-l)}
                                \mathcal R_D(X,x-l)\,dl .          \tag{7}
$$
因而在每条非固定切线上，在任一 $R$，(3) 的磁点 Rayleigh 商对过去尺度作这份平均后严格小于 $2\nu(X_{[R]})$。反向若已有尺度律，则磁二点纯幂、双原函数为零，由 (3) 有 $W(R)=2\nu(X)$。故 (7) 左边的非正号，只在每条切线选一枚 $R$，也是完整 C 的必要且充分条件。此处仍缺下盖。式 (7) 允许试探时只用一组固定的光向单磁向量，完全不需取真实谱底。

[scalar]: ../../../20261211-conformal-locality/light/scalar.md
[line]: ../../../20261211-conformal-locality/light/single.md
[upper]: ../../../20261211-conformal-locality/escape/length/upper.md
[middle]: ../../../20261211-conformal-locality/escape/length/README.md
[select]: ../ground/selection.md
