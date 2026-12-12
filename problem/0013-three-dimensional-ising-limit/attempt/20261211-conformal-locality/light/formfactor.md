# 任意磁质量的剪切振幅与横向接触

在[两种极化反演 (1)–(6)](polar.md)的前提下工作，采用该稿的 $x,w,q$，其中 $0<w<1$、$q\ne0$。$m$ 是磁质量算子的输入变量，$N$ 是其输出。下文只要求输出 $N$ 在某个正紧段。$A_q=J^*\mu(e^{iqy})J$ 作用于 $L^2(\rho_X)$。由磁标量的横反射，$A_{-q}=A_q$。不要求 $A_q$ 与质量对易。

## 公式

定义
$$
 \begin{gathered}
    T_k=\frac{k^2+N^2}{w},\qquad
    \lambda_k=T_k-N^2+(1-w)q^2,\qquad
    C_k=T_k-2qk+wq^2,\\
    R_\lambda(m)=(m^2+\lambda)^{-1},\\
    \mathcal B_q(k,N)=
          C_k^2(A_q R_{\lambda_k})(N)-T_k+4qk .
 \end{gathered}                                                       \tag{1}
$$
$\lambda_k$ 在 $A_q$ 作用后才代入，见[预解式稿 (1)](resolvent.md)。用[极化稿 (1)–(2)](polar.md)的公式将 $\mathcal F_q$ 延到 $x<0$，即 $\Pi_q$ 为偶函数，$\partial_w+iqx$ 保留有号的 $x$。这个延拓也由磁点和两行在横反射下的奇偶性直接得到。则对任意实横动量 $k,p$，
$$
 \boxed{\qquad
  \int_{\mathbb R}(e^{ikx}-e^{ipx})\mathcal F_q(w,x;N)\,dx
             =-\frac{\pi}{2q^2}
                        [\mathcal B_q(k,N)-\mathcal B_q(p,N)] .
 \qquad}                                                            \tag{2}
$$
左边在任一正质量紧段的 $L^2$ 绝对收敛。$k,p$ 可在同一开带 $|\Im k|,|\Im p|<\sqrt{1-w}\,d$ 取值，$d$ 是所用磁质量的正下界。式 (1) 中 $-T_k+4qk$ 的差不能直接删去。若只在物理横坐标非零处检验，整份横动量多项式都不影响读数。

## 收敛与换元

令 $j_a=A_q f_a,\ f_a(m)=e^{-a m^2}$。热波具有
$$
       \|a^j\partial_a^j(j_a-f_a)\|_2
                \le C_j q^2 a\,(a^{-\delta_+/2}+a^{-\delta_-/2}),
                              \qquad j=0,1,2,\ldots .              \tag{3}
$$
用均值零给出的 $|\mu(e^{iqy})-1|\le q^2\Lambda^2/2$ 与[热波图上盖](scalar.md#Gaussian-的图上盖)。在 $N$ 正紧段上，$j_a\to1$，$j'_a$ 的二次范数至多 $C_q a^{-\delta_+/2}$，$j''_a$ 的二次范数至多 $C_q a^{-1-\delta_+/2}$，此处 $a\le1$。

先将极化稿 (1) 的热时换成 $a=wu$。这样
$$
      \Pi_q=\frac{\sqrt\pi}{2}
             \int_0^\infty u^{-5/2}e^{-x^2/(4u)}
              e^{-u[(1-w)N^2+w(1-w)q^2]}j_{wu}\,du .
$$
在这个形式下对 $w$ 求导不落到横向 Gaussian 上。对这个积分施以 $(\partial_w+iqx)^2$，再乘 $e^{ikx}-e^{ipx}$。在 $u\le1$，前两阶 $w$ 导数所作用的内部指数与 $j_{wu}$ 之积，在正紧段的二次范数依次至多为
$$
                   C,\quad C u^{1-\delta_+/2},\quad
                                  C u^{1-\delta_+/2} .
$$
带正次数的 $w$ 导数都得到同一上盖。指数差为 $O(|x|)$，积分 $\int |x|^j e^{-x^2/(4u)}dx=C_j u^{(j+1)/2}$。因此只有两次 $w$ 导数的项在乘 $u^{-5/2}$ 后至多为 $C u^{-1/2-\delta_+/2}$，交叉项与两次横坐标项亦可积。在 $u\ge1$ 用 $e^{-u(1-w)N^2}$。复带内取紧片，用 $\int |x|^j e^{-x^2/(4u)+|\Im k||x|}dx$ 的配方，同样成立。由此得到绝对收敛与换序。

## 接触多项式

横变换用 $e^{ikx}$，所以 $\partial_w+iqx$ 变为 $\mathcal D=\partial_w+q\partial_k$。令
$$
       E_k=k^2+(1-w)N^2+w(1-w)q^2=w\lambda_k,\qquad
       d_k=\mathcal D E_k=2kq-N^2+(1-2w)q^2 .
$$
关键是 $\mathcal D^2 E_k=0$。对 $e^{ikx}$ 的项先留 $u$ 下截断。横积分后的未乘系数部分是
$$
     \mathcal D^2(e^{-u E_k}j_{wu})
             =u^2 e^{-uE_k}(j''_{wu}-2d_k j'_{wu}+d_k^2 j_{wu}).
$$
现把 $u$ 换回 $a$，则 (2) 左边为 $-\pi/(2q^2)$ 乘以下表达式在 $k,p$ 上的差，
$$
       \int_0^\infty e^{-a\lambda_k}
                   (j''_a-2d_k j'_a+d_k^2 j_a)\,da .
$$
只对差解除下截断。分部积分两次，大端指数消失。小端的 $j'_a$ 因两指数相减为 $O(a)$ 而无贡献，$j_a$ 则趋一。因此所得为
$$
     (\lambda_k-d_k)^2(A_q R_{\lambda_k})(N)-\lambda_k+2d_k
$$
的差。由 $\lambda_k-d_k=C_k$、$-\lambda_k+2d_k=-T_k+4qk-N^2+(1-3w)q^2$ 即得 (2)。这也说明若在 $a$ 下端直接忽略接触，会多保留什么。

## 两个检验

取 $p=-k$，则
$$
 \boxed{\quad
   \int_{\mathbb R} i\sin(kx)\mathcal F_q(w,x;N)\,dx
     =\frac{2\pi k}q
       \big[(T_k+wq^2)(A_q R_{\lambda_k})(N)-1\big].
 \quad}                                                             \tag{4}
$$
对每个非零实 $q$，只读正质量段、全部 $k$ 的奇横分量就能恢复 $A_q$。确实除去 $k=0$ 后可在共同的满测集上先取可数有理 $k$。对固定 $N$，$\lambda_k$ 在 $\big((1-w)(N^2/w+q^2),\infty\big)$ 稠密。解析版本可直接由 $\int_0^\infty e^{-a\lambda}j_a(N)\,da$ 给出，因 $\int_0^\infty e^{-a/n}\|j_a\|_2\,da<\infty$ 对每一正整数 $n$ 成立。在该满测集上由解析性得全部 $\lambda>0$。对一切正质量段穷尽后，$A_q R_\lambda$ 就已知。预解式的张成稠密于磁质量空间，理由是若一向量与全部预解式正交，则先对 $\lambda$ 作 Laplace 唯一性得到与全部热波正交，再对 $m^2$ 作同样论证。这里的恢复是唯一性陈述，没有断言数值稳定。

另在 $q\to0$ 时，由二阶矩与 (3)，在任何正质量紧段有
$$
      (A_q R_{\lambda_k})(N)
        =\frac{1}{T_k+(1-w)q^2}
           -\frac{q^2}{2}
             (J^*\Lambda^2J R_{T_k-N^2})(N)+o(q^2).
$$
这可在热积分中以 $\Lambda^2 J f_a$ 的范数支配后逐项取极限。代入 (1)，零阶与一次项恰好消去，二阶系数是
$$
          7w-1-\frac{4N^2}{T_k}
                -\frac{T_k^2}{2}(J^*\Lambda^2J R_{T_k-N^2})(N) .
$$
$7w-1$ 在差中相消。故 (2) 右端极限为[迹预解式 (2)](resolvent.md)的 $-1/2$，与 $Z=-J_\ell1/2$ 的正长度约定相合。没有要求质量端 $\partial_a j_a|_{a=0}$ 单独有极限。
