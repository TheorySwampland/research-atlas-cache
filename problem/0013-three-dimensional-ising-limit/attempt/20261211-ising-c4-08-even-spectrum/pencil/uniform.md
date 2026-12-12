# 五分之六阶在整个横窗球上一致消失

本端 Lacia。使用[横频壳 (1)–(7)](shell.md)、[纵向低动量波 (1)–(9)](soft.md)及[五分之六阶消项 (3)–(10)](vanish.md)的全部候选前提，特别是[位置概率纯奇异](../normal/singular.md#结论)。这里把固定调制族改成任意归一的二阶导数。始终在同一枚实际切线的有限中心窗上，位置谱用与 $Y$ 合并后的完整位置概率 $\nu$。

## 结论

对原点推进 Gaussian 测试 $x$ 的有限复张成，以及任意固定紧区间 $K$，
$$
 \boxed{\quad
    \lim_{A\to\infty}\,
       \sup_{\substack{f\in C_c^\infty(K)\\ \|f''\|_2\le1}}
             A^{5/6}\|\mathbf1_{\{A\le a\le2A\}}H_f x\|=0 .
       \quad}                                                       \tag{1}
$$
取固定正紧 $b$ 带 $I$ 及 $z=\mathbf1_I(b)x$。同一上确界中，
$$
 \boxed{\quad
       S^{2/3}\|\mathbf1_{\{K_*>S\}}K_*G_f z\|
          +S^{-1/3}\|\mathbf1_{\{K_*\le S\}}K_*^2G_f z\|
                        \ \longrightarrow\ 0,\qquad S\to\infty .
       \quad}                                                       \tag{2}
$$
这里 $K_*=\sqrt{2ab}$。按壳求平方和即由 (1) 得 (2)，低带在任一固定有界能段的部分另用 $\|f\|_\infty\le C_K$。本页只需同一横窗用于整个中心窗。

## 变动的横向振幅

记 $P=A^{1/3}$、$\delta=P^{-3}$。沿用[消项稿的记号](vanish.md#移回真空波的频差) $\varphi,Z,v_{P,q},R_x$。以下令 $h_P$ 支在共同紧区间，$\|h_P\|_2\le C$。取固定实紧区间 $J$，要求对任意固定阶 $n\ge0$，
$$
 \|h_P^{(n)}\|_2\le C_n P^n,\qquad
       \int_{k/P\notin J}(1+|k|)^{2n}
                   |\widehat h_P(k)|^2\,dk=O_{n,l}(P^{-l})
                                \qquad(l\ge1).                     \tag{3}
$$
允许把 $J$ 略扩大后再用此条件。乘固定光滑紧窗时，对任何包含 $J$ 于内部的固定紧区间，(3) 仍成立，由 Fourier 卷积迅降可见。对有界距离的平移亦一致。

对固定实 $q,r$，可用
$$
 \boxed{\quad
      \|R_x(v_{P,q}(h_P)-v_{P,r}(h_P))\|
          \le C_\varphi\sqrt{|q-r|}\,\|x\|\|h_P\|_2+o(1)
     \quad}                                                        \tag{4}
$$
于同一侧楔的有限张成。小量允许依赖测试表示、$J,q,r$ 及 (3) 中的上盖。关键在主项常数与这些无关。

说明 (4)。按照[消项稿 (4)](vanish.md#移回真空波的频差)，差波在 $a,k,M$ 坐标中等于
$$
        P^{-1/2}\widehat h_P(k) F(a/P^3,M/P,k/P)+o(1),
$$
其中
$$
     F(\alpha,m,\ell)=
           c_\theta\chi(\alpha)\alpha\widehat\rho(\alpha)
                    [Q(m,\ell+q)-Q(m,\ell+r)] .
$$
此处 $\rho$ 仍为法向窗。固定正紧 $m$ 带后，纵窗因子对 $\ell\in J$ 一致趋于常数，带外用 $C\min(1,|q-r|/m)$ 的平方积分，故误差在 Hilbert 范数中趋零。$\ell$ 带外由 (3) 及同一差分上盖处理。每个截面的范数至多 $C_\varphi\sqrt{|q-r|}\|h_P\|_2$，仍用累积质量上盖即可。

需将[纵向低动量波 (2)](soft.md#结论)推广到上述 $F,h_P$。在该稿的单位中波系数为 $\sqrt P\,\widehat h_P(P\ell)F(\alpha,m,\ell)$。$\ell\mapsto F(\cdot,\cdot,\ell)$ 在 $J$ 上连续取值于 $L^2(d\alpha\,dm/\alpha)$，由差分上盖给支配收敛。对每个固定 $\ell$，仍可用选定楔内的窗 $l_j$ 的系数
$$
       \widehat l_j(\alpha,\beta)\tau_j(\alpha,m,\ell),\qquad
                \beta=(m^2+\ell^2)/(2\alpha)
$$
逼近。事实上三个列仍张成三标签，因相对 $\ell=0$ 只多一份三角换基。此时 $d\alpha\,dm/\alpha$ 在 $(\alpha,\beta)$ 上成为
$\mathbf1_{\{2\alpha\beta>\ell^2\}}(2\alpha\beta-\ell^2)^{-1/2}\,d\alpha\,d\beta$。乘 $(1+\alpha)^4(1+\beta)^4$ 后仍为闭正象限支撑的温和测度，其有界盒质量有多项式上盖，由变回 $m$ 即可看出。所需 Fourier 稠密性可逐变量证明。将正交向量的共轭乘该权测度，以第二变量的一份允许 Fourier 窗积分，第一变量上得到正半轴支撑的复测度，总变差有多项式增长。按[低动量稿的单边唯一性](soft.md#换到应力波的单位)，其变换在第一窗的开区间消失，故该测度为零。第一窗现可任意，再对第二变量同样处理，得到原正交向量为零。单边证明中除以 $(1+s)^n$ 后若只得有限测度，边值仍有界，须排除常数倍 $e^{-iv}$，这由原频率非负立即成立。

每份逼近系数也连续依赖 $\ell$，由 $(1+\alpha+m^2/(2\alpha))^{-n}$ 支配。用紧性和有限连续分割，再将分割函数在 $J$ 上一致逼近为有限个 $e^{it_j\ell}$ 的线性组合，得上述逼近在 $J$ 上一致。相位只需把[低动量稿 (5)](soft.md#换到应力波的单位)中的 $h_P(Y/P)$ 改成 $h_P((Y-t_j)/P)$。在 $\ell\notin J$ 的余量仍由 (3) 处理。

对[低动量稿 (7)–(9)](soft.md#四份应力的统一上盖)的格子上盖，现把归一因子放在各格内部。将
$P^{-1/2}h_P((Y-t_j)/P)$ 在整数格 $n$ 的固定宽邻域上的有限阶导数上确界之和记为 $w_n$，按所需窗和位移取有限和。由一维局部 Sobolev 不等式和 (3)，$\sum_n w_n^2\le C$。故四格总和仍有界。具体地固定两个外间隙 $i,j$，对其余位置求和至多付
$$
        \left(\sum_n w_n w_{n+i}\right)
        \left(\sum_m w_m w_{m+j}\right)\le C .
$$
再积 $(1+\max(i,j))^{-3}$ 即可。于是该稿 (2) 的证明逐式保留，分别作用于两楔代表就得到 (4)。同样的论证适用于每个满足 (3) 的序列，所以若再含一枚在紧区间内变动的平移，余项可对这些平移一致取小。

## 移出零频并取两次原函数

先令 $J\subset[-q/2,C]$，$q>0$ 固定。取实光滑紧支 $\beta_0$，在 $J$ 的邻域为一，支在 $(-3q/4,C+1)$ 内，$0\le\beta_0\le1$。对任意固定 $r\ge q$，取
$$
       m_r(\xi)=-\beta_0(\xi)/(r+\xi)^2,\qquad
                 l_r(\xi)=-i\beta_0(\xi)/(r+\xi).
$$
用 $\gamma$ 表固定光滑紧窗，在 $h_P$ 支撑的共同正邻域为一，$0\le\gamma\le1$。令 $|s|\le1$，
$$
 \begin{aligned}
        h_{P,s}(y)&=h_P(y-s),\qquad \gamma_s(y)=\gamma(y-s),\\
        f_{P,r,s}(\theta)&=
                P^{-2}e^{irPy}\gamma_s m_r(D_y/P)(\theta h_{P,s}),
                                  \qquad D_y=-i\partial_y ,\\
        L_{P,r,s}(\theta)&=
                  P^{5/2}\varphi(a/P^3)H_{f_{P,r,s}(\theta)} .
 \end{aligned}
$$
$\theta$ 为固定光滑紧窗或常数一。由 (3) 和卷积核迅降，
$$
        f_{P,r,s}(\theta)''=
              e^{irPy}\theta h_{P,s}+O_{L^2,n}(P^{-n})
                                      \quad(n\ge1).
$$
这是因为频率截断在 $J$ 的邻域为一，$\gamma_s$ 的导数则与输入支撑隔开固定距离。各固定阶导数至多多项式增长，二阶导数二次范数一致有界。故由[横频壳 (2)](shell.md#先在外端截断法向能量)和[消项稿 (3)](vanish.md#移回真空波的频差)中的换位估计，
$$
          e^{-irPZ}L_{P,r,s}(\theta)x
               =R_x v_{P,r}(\theta h_{P,s})+o(1)
                                                                    \tag{5}
$$
一致于 $s$。换位中只付 $\|\theta h_{P,s}\|_2+\|y\theta h_{P,s}\|_2$，不微分横向振幅。对于 $\theta h_{P,s}$ 的频率带可在 $J$ 与 $\beta_0=1$ 的边界之间取一枚略大的固定紧带。

## 平移平均后再作位置谱分割

沿用[消项稿](vanish.md#不作移频时的能量与对易)的 $\mathcal D$。将 $s$ 在 $[-1,1]$ 上取二次范数，记为 $\|\cdot\|_{\rm av}$，无需归一化。置 $H_0=\sup_P\|h_P\|_2$。对 $w\in\mathcal D$，
$$
 \begin{aligned}
    \limsup\|L_{P,r,s}(\theta)w\|_{\rm av}
      &\le C_\varphi H_0 r^{-1}\|\sqrt{bG_{|\theta|^2}}w\|,\\
    \limsup\|L_{P,q,s}(\theta)w\|_{\rm av}
      &\le C_\varphi H_0\left(
                \sqrt{|q-r|}\,\|\theta\|_2\|w\|
                     +r^{-1}\|\sqrt{bG_{|\theta|^2}}w\|\right)
                                       \quad(\theta\text{ 紧支}).
 \end{aligned}                                                       \tag{6}
$$
为证第一式，先用[消项稿 (7)](vanish.md#不作移频时的能量与对易)。$\|f_{P,r,s}\|_\infty\le C P^{-3/2}$，即尺度 $P$ 卷积核从二次范数到一致范数只付 $\sqrt P$，故在 $P\|\sqrt a H_f w\|$ 中的第一项消失。另有
$$
   P f_{P,r,s}'(\theta)
     = e^{irPy}\left(\gamma_s l_r(D_y/P)(\theta h_{P,s})
              +P^{-1}\gamma_s' m_r(D_y/P)(\theta h_{P,s})\right).
$$
固定 $y$ 时，$\|h_P(y-\,\cdot\,)\|_{L^2(ds)}\le H_0$。第二项在 $s$ 的二次范数中由卷积核一致的一次范数给 $O(P^{-1})$。首项把 $\theta$ 移出卷积也只付 $O(P^{-1})$，因为多出核的一阶绝对矩和 $\|\theta'\|_\infty$。剩余的 $l_r(D_y/P)h_{P,s}$ 在 $s$ 的二次范数中至多为 $4H_0/r$，由全轴平移及 Plancherel 即得。因此
$$
       \|P f_{P,r,s}'(\theta)(y)\|_{L^2(ds)}
                      \le (4H_0/r)|\theta(y)|+O(P^{-1})
$$
一致于 $y$。对位置概率积分给 (6) 首式，以及从 $\mathcal D$ 图到平移平均空间的一致有界性。第二式先对同一侧楔的有限张成使用 (4)、(5) 和
$$
           \int_{-1}^1\|\theta h_{P,s}\|_2^2\,ds
                        \le H_0^2\|\theta\|_2^2 ,
$$
再用首式及图稠密传给全部 $w$。

在 $b\le D$ 带上，由[消项稿 (8)](vanish.md#不作移频时的能量与对易)中相同的预解对易式，
$$
       \|[L_{P,q,s}(1),H_j]\mathbf1_{\{b\le D\}}\|
                       \le C_{D,j,q} P^{-1/2}
$$
对每个固定光滑紧剖面 $j$ 一致于 $s$，因为 $P^{5/2}\|f_{P,q,s}(1)\|_\infty=O(P)$。故可照[位置谱分割](vanish.md#在位置谱上按零测集分割)对 $\|L_{P,q,s}(1)w\|_{\rm av}^2$ 取子列极限，得到与全部位置谱投影对易的有界正型。用 (6) 第二式于 $\theta$，首式取 $r=q$ 用于 $1-\theta$，即得该稿 (9) 的同式，常数多乘 $H_0$，原处 $g=1$。首式对 $1-\theta$ 可直接使用，或乘共同紧截断，后者仍使位置上盖不增。于是按 $\nu((1-\theta_j)^2)<\epsilon$ 作谱分割，先送 $\epsilon\downarrow0$ 再送 $r\to\infty$，同样得零型。用 (6) 首式去 $b$ 上端。结论为
$$
                   \|L_{P,q,s}(1)w\|_{\rm av}\to0
                                       \qquad(w\in\mathcal D).
                                                                    \tag{7}
$$

## 从平均回到原窗

对 $x$ 属给定的推进 Gaussian 族，由横向协变，
$$
        \|L_{P,q,s}(1)x\|=\|L_{P,q,0}(1)e^{isk}x\| .
$$
确实整窗随 $s$ 一起平移，只多一个标量相位。右边作为 $s$ 的函数一致 Lipschitz。对 $k x$ 和其横移用[横频壳 (4)](shell.md#只按二次范数付一阶图)的证明，只付
$$
       C_x P\big(\|f_{P,q,0}(1)'\|_2+\|f_{P,q,0}(1)\|_\infty\big)
          \le C_{x,q}.
$$
输入常数只依赖 $x$ 与 $k x$ 的平移图，横移后不变。故由 (7) 得 $\|L_{P,q,0}(1)x\|\to0$。再由 (5) 及 (4) 与零频的比较，
$$
       \limsup\|R_x v_{P,0}(h_P)\|
               \le C_\varphi\sqrt q\,\|x\| H_0 .                    \tag{8}
$$
若 (3) 的频带 $J\subset[-C,q/2]$，向负侧移频 $-q$，取 $-r$ 代 $r$，用支撑在 $(-C-1,3q/4)$ 的 $\beta_0$，得到同一 (8)。以上均是固定正 $q$ 后送 $P\to\infty$。

## 覆盖全部二阶导数

最后任取 $f=f_P$ 满足 (1) 的上确界条件。固定 $C\ge2$，依[横频壳的分频法](shell.md#在横频低带上精确取两次原函数)，以 $\beta(D_y/(CP))f$ 乘共同紧截断作 $f_0$，其中 $\beta$ 支在 $(-1,1)$ 且在零附近为一。高带在 (1) 的量级中，用该稿 (4) 上盖
$$
             P^{5/2}\|\varphi(a/P^3)H_{f-f_0}x\|
                             \le C_{x,K}/C+o(1).
$$
对 $f_0$ 由横频壳 (2)，所求向量是 $R_x v_{P,0}(f_0'')+o(1)$。取 $0<q<1$，将 $\beta(\xi/C)$ 平滑分割成两项，分别支在 $(-q/4,C)$、$(-C,q/4)$，两项模均不超过一。分割后仍各自乘同一紧截断，二阶导数分别满足 (3)，可取 $J=[-q/2,C]$ 与 $[-C,q/2]$。确实未乘截断前频带有正余量，卷积核在物理截断的过渡处有任意幂小量。两项的二阶导数二次范数上极限各至多为一。于是对两项分别应用 (8)，给
$$
       \limsup P^{5/2}\|\varphi(a/P^3) H_f x\|
             \le C_{x,K}/C+2 C_\varphi\sqrt q\,\|x\|
$$
于同一侧楔的张成。送 $q\downarrow0$、$C\to\infty$，再除去法向窗，就得到 (1)。任意两侧的有限和最后逐项相加。这里保留先后次序，未从这个小量推出固定的额外幂。
