# 纵向一次矩的临界消项

本端 ising-c2-08，Lacia。采用[法向局域性 (1)–(6)](local.md)、[反向零旋转读数 (1)–(5)](axis.md)及其物理候选输入。固定同一有限中心窗和同一族推进 Gaussian 测试 $x$。保留 $a,b,N$ 和 $T_{\mu\nu}$ 的约定，$\lambda$ 是任一紧支实或复 Gevrey 窗，阶数严格在一和二之间。令 $\lambda_\delta(u)=\delta^{-1}\lambda(u/\delta)$，$d>0$ 固定，$L=d/\delta$，$\zeta$ 为局域稿中的纵向截断，$\zeta_L(v)=\zeta(v/L)$。

## 结论

取 $h\in C_c^\infty(\mathbb R)$，用 $du\,dv\,dy$ 积分。则
$$
    \boxed{\qquad
         \delta^{1/4}\left\|(1+b)^{-1}
              \int\lambda_\delta(u)\zeta_L(v)\,v h(y)
                                  T_{vv}(u,v,y)\,x\right\|
                          \ \longrightarrow\ 0 .
    \qquad}                                                         \tag{1}
$$
不要求 $\int h=0$ 或 $\int\lambda=0$。这里 $\delta\downarrow0$ 时纵向伸展为 $d/\delta$，并未首先取整条光线。式 (1) 是相对量级的消项。未给出不乘 $\delta^{1/4}$ 的一致向量上盖。

## 二次旋转的上盖

先附加 $\int\lambda=0$，写
$$
     A_\delta=\int\lambda_\delta\zeta_L f T_{vv},\qquad
        w_\delta=\delta^{-3/4}A_\delta x,\qquad
           W_\delta=(1+b+\delta a)^{-1},
              \qquad f\in C_c^\infty(\mathbb R).
$$
有
$$
       \sup_{0<\delta<1}
               \|(1+b)^{-1}(\delta N)^2w_\delta\|<\infty .           \tag{2}
$$
只须在 $\delta$ 足够小处证明。对 $N$ 的一、二次导数先在光滑域使用紧支应力的协变式。对测试的导数为 $-(y\partial_u+v\partial_y)$，对两个下标分别将 $v$ 换成 $y$、$y$ 换成 $u$、$u$ 换成零。故
$$
 \begin{aligned}
    (i\operatorname{ad}_N)^2 A_\delta
       =\int\zeta_L\big[
        &(y^2\lambda_\delta'' f+
                  v\lambda_\delta'(2yf'+f)+v^2\lambda_\delta f'')T_{vv}\\
        &-4(y\lambda_\delta'f+v\lambda_\delta f')T_{yv}
                           +2\lambda_\delta f(T_{uv}+T_{yy})\big].
 \end{aligned}                                                       \tag{3}
$$
这里 $\lambda_\delta'$ 是对物理 $u$ 的导数。下文将 (3) 乘 $\delta^{5/4}$，即 (2) 所需幂。另两项中至多一份 $N$ 对易，应用[小横窗估计 (3)](axis.md#小横窗上的一阶估计)与[局域稿 (5)](local.md)于 $Nx,N^2x$ 即足。

首项将法向形换成 $\lambda''$，横窗换成 $y^2 f$，净幂为 $\delta^{-3/4}$，由局域稿 (3)、(5) 有界。第二项和第四项的净幂均为 $\delta^{1/4}$。第二项由[旋转稿 (4) 的纵向权估计](axis.md#小横窗上的一阶估计)直接控制，第四项把 $yf$ 取一份有界原函数后用同段 $T_{yv}$ 估计。

剩余三项按 02 [局部流的两侧代表 (13a)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#局部流的交换)及[纵向图权](../../20261211-ising-c4-02-entropy/audit/mixed.md#带权的旋转导数)取真空上盖。在同一扩楔中用宽度 $C\delta$ 的纵向阶跃，对 $v^r\zeta_L$ 乘任一侧阶跃所得两窗，其 Fourier 变换一致受
$$
             C_r\min(L^{r+1},b^{-r-1})
                          \qquad (r=0,1,2)
$$
控制，用 $r+1$ 次纵向分部即可。紧流和扩楔的替换仍按局域稿 (5) 的有限 Taylor 式。应力的三个系数依次受 $C b^2,\ C b\sqrt{ab},\ C ab$ 控制，横窗给平方可积的 Fourier 因子。吸收法向 $\lambda_\delta$ 的迅降后，范数平方各自至多为
$$
        C\delta^{-1/2}\int_0^\infty
               (1+b)^{-2}b^{-1/2}|q(b)|^2\,db ,
$$
其中三份 $q$ 及总上盖为
$$
 \begin{array}{c|c|c}
      &q(b)&\text{范数平方}\\ \hline
    v^2 T_{vv}& b^2\min(L^3,b^{-3})&O(\delta^{-2})\\
    v T_{yv}& \delta^{-1/2}b^{3/2}\min(L^2,b^{-2})
                                            &O(\delta^{-2})\\
    T_{uv},T_{yy}&\delta^{-1}b\min(L,b^{-1})
                                            &O(\delta^{-5/2}).
 \end{array}                                                         \tag{4}
$$
这里在 $b=L^{-1}$ 拆开，并使用 $M=\sqrt{b/\delta}\,r$ 读质量上盖。故乘 $\delta^{5/4}$ 足够，证 (2)。这些上盖对任意固定形状的 $\lambda$ 均有意义，首项用的是 $\int\lambda''=0$。

## 差商的两次极限

取 $l$ 有界，$l'=y f'-f$，故 $l''=y f''$。记
$$
         v_\delta=F_{\delta,x}(l,s\widehat\lambda(s)).
$$
则
$$
  \lim_{t\to0}\limsup_{\delta\downarrow0}
          \left\|\frac{e^{it\delta N}-1}{t}w_\delta-i v_\delta
               \right\|=0 .                                        \tag{5}
$$
先以[局域稿 (5)](local.md)将 $w_\delta$ 换成 $F_{\delta,x}(f,\widehat\lambda)$，取固定 $t$，误差趋零。又 $l$ 在两端为常数，可用光滑紧支截断由[局域稿 (3)](local.md)逼近，因其二阶导数在 $L^2$ 收敛。故可用[联合极限 (1)](axis.md)。平方范数在任一已有联合极限的子列上即趋于
$$
       \int |f''(y)\widehat\lambda(s)|^2
                  \left|\frac{e^{itsy}-1}{t}-isy\right|^2
                                          d\Sigma_{x,x}(y,s).
$$
此积分至多 $C_{x,f,\lambda} t^2$，常数与所选子列无关。确实用二阶 Taylor 余项和[二幂上盖 (2)](axis.md)，$s^4|\widehat\lambda(s)|^2$ 在两端都可求和。按达到上极限的子列再抽取即得 (5)。

为把 (5) 变为导数消项，注意 $|r|\le1$ 时有
$$
       \|W_\delta e^{ir\delta N}u\|\le C\|W_\delta u\| .
$$
共轭仅将 $b$ 换成 $b\pm r\delta k+r^2\delta^2a/2$，$k^2\le2ab$，原来的 $1+b+\delta a$ 和变换后的量一致可比。这些都是平移的交换谱函数。因此 Taylor 积分余项和 (2) 给
$$
   \left\|W_\delta
        \left(\frac{e^{it\delta N}-1}{t}-i\delta N\right)w_\delta
                      \right\|\le C |t| .
$$
与 (5) 合并，得 $\|W_\delta(\delta N w_\delta-v_\delta)\|\to0$。

现在回用[反向零旋转 (4)](axis.md)。第一项乘 $\delta^{1/4}$ 后等于 $i v_\delta+o(1)$，第三项及 $A_\delta Nx$ 乘该幂趋零，故
$$
         \delta^{1/4}
          \left\|W_\delta\int\lambda_\delta\zeta_L v f'T_{vv}\,x\right\|
                          \longrightarrow0 .                       \tag{6}
$$
此处与 $i\delta N w_\delta$ 对照的是 $i v_\delta$，二者符号相同。

## 解除三项限制

先记 $Y_\delta(h,\lambda)=\int\lambda_\delta\zeta_L v h T_{vv}$。由[一次旋转的带权真空估计](axis.md#小横窗上的一阶估计)，不需法向消矩，
$$
      \limsup_{\delta\downarrow0}\delta^{1/4}
           \|(1+b)^{-1}Y_\delta(h,\lambda)x\|
                         \le C_{x,\lambda}\|h\|_2 .                 \tag{7}
$$
常数可独立于固定的 $d>0$，因为只用 $b^{-2}$ 的纵向界。将 $\delta a$ 作用在受估向量上，交换后仅有法向形 $\lambda'$ 及 $\delta ax$ 两份，仍有固定上盖。故在 $\delta a>S$ 上，(7) 的左侧可改为 $O_{x,h,\lambda}(1/S)$。在补集内，$(1+b)^{-1}\le(1+S)W_\delta$，所以 (6) 对 $(1+b)^{-1}$ 也成立。再由紧支光滑函数的导数在 $L^2$ 的稠密性和 (7)，允许任意 $h$。

最后任取积分一的紧支 Gevrey 函数 $\lambda_0$，$P>1$。从 $\lambda$ 中减去 $(\int\lambda) P^{-1}\lambda_0(\cdot/P)$，所得消矩窗已满足 (1)。余项用尺度 $P\delta$ 的 (7)，纵向参数取 $Pd$，所得上极限至多 $C P^{-1/4}\|h\|_2$。先在固定 $P$ 下取上极限，再送 $P\to\infty$，即证 (1)。
