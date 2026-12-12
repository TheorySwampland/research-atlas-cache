# 同楔两份边值的斜线积分

Lacia，t16v，2026-12-12。接[同楔半轴延拓 (1)–(4)](continuation.md) 及其候选前提。仍用 $t,y$ 表两枚独立纵移。取实紧支横源、翻号偶的短长度记录 $v_i$，无需强收敛或自旋控制。下面给出约束**跨过一条楔棱以后的整段**的恒等式。检验可以跨过任一条棱，但不能跨进负负象限。

## 可检验的直线

记前稿去掉 $\mu$ 的两份读数为
$$
 F_i(t,y)=\langle bZ,C_t D_y\Omega\rangle,\qquad
 F'_i(t,y)=-\langle D_y^* C_t^*\Omega,bZ\rangle .
$$
它们在 $t,y\ge0$ 上相等。确实前稿 (2) 可直接取 $q=0$。两份读数在整个实平面及任意固定阶导数上一致有界，由记录稿负图及局域元的平移光滑性给出。定义
$$
 \mathcal F_i(t,y)=
 \begin{cases}
       F_i(t,y), & t>0,\\
       F'_i(t,y), & t<0,\ y>0,\\
       0, & t<0,\ y<0 .
 \end{cases}
$$
轴上的值无关。取 $k=6$、$\varphi\in C_c^\infty(0,\infty)$，令 $f=\varphi^{(k)}$。若 $w\in C_c^\infty(0,\infty)$，置
$$
       h(t,y)=\int_0^\infty w(l) f(t+ly)\,dl .
$$
则 $h$ 可积，且
$$
 \boxed{\qquad
       \lim_{i\to\infty}
          \iint_{\mathbb R^2} \mathcal F_i(t,y) h(t,y)\,dt\,dy=0 .
       \qquad}                                                     \tag{1}
$$
因此对任一逐点子列极限，沿 $t+ly=s$ 积分的第六阶 $s$ 导数在 $l,s>0$ 上为零，按上述联合分布意义读。普通直线积分可能没有绝对收敛，本页不先对一枚斜率取积分再平均。负负象限的补值没有参与 (1)。

证明先取
$$
         w(l)=\frac{l^m}{(1+l)^{m+n}},\qquad
                           m,n\ge k+4
                                                                    \tag{2}
$$
为整数幂。关键在于对这些权，测试在两块混合象限分别可沿前稿 (4) 允许的**任意窄**复射线展开。

## 高频率的消去

取 Fourier 核 $e^{-i(\alpha t+\beta y)}$。按温和分布
$$
              \widehat h(\alpha,\beta)=
         2\pi |\alpha|^{-1}\widehat f(\alpha) w(\beta/\alpha)
                                  \mathbf1_{\alpha\beta>0}.
                                                                    \tag{3}
$$
由每个 $l$ 的线性换元和 Fourier 反演直接得到，对测试先积 $l$ 时 $w$ 可积。原点不给额外的项。把 (3) 分成正正和负负两块 $h_+,h_-$ 的变换，则它们以及 $\widehat h_+/\beta,\widehat h_-/\alpha$ 都在 $H^2(\mathbb R^2_{\alpha,\beta})$，可用各开象限内的紧支光滑函数逼近，同时保留所列四份收敛。核对时，离开两轴可直接取截断。靠近原点时因为 $\widehat f$ 有 $k$ 次零点，除过一次线性因子的函数及至多二阶导数受
$C_j |(\alpha,\beta)|^{k-2-j}$ 控制，$0\le j\le2$，角权及导数有界。沿 $\beta=0$ 还有 $m$ 次零点，沿 $\alpha=0$ 有 $n$ 给出的衰减。更具体地，在 $|\beta|\ge|\alpha|$ 且 $|\beta|\ge1$ 处，$w(\beta/\alpha)$ 及其至多二阶频率导数有
$C_j|\alpha|^{n-j}|\beta|^{-n}$ 上盖；沿大 $|\alpha|$ 端还可用 $\widehat f$ 的快降。用固定形状的轴向和原点截断即可。Plancherel 和 Cauchy 给这些函数的逆变换都在 $L^1$，特别 $h$ 可积。

令 $T=[T_q]_Q$、$U=[U_q]_Q$、$V=[V_q]_Q$，见前稿 (1)。$U$ 关于 $y$ 只有非负频，故与 $h_+$ 的不取共轭积分为零。$V$ 关于 $t$ 只有非正频，故与 $h_-$ 的积分为零。另两项各以一次原函数配对，[正半轴估计](continuation.md#全实轴的频率上盖) 给出
$$
          \left|\iint T h\right|\le C_{w,f} Q^{\gamma-1/2}.
                                                                    \tag{4}
$$
这里与 $h_-$ 配对只保留 $P_{t,+}\partial_t U$，与 $h_+$ 配对只保留 $P_{y,-}\partial_y V$。先在频率紧支且离轴的逼近上作，再以四份 $L^1$ 收敛恢复，故无需定义在零频点的锐乘子。

## 两块混合象限

先记下前稿 (4) 的尺度一致版本。取固定的
$$
            0<\theta<\pi(1-2\gamma),\qquad
            0<e<1/2-\gamma-\theta/(2\pi).
$$
对 $y\ge0$ 置 $R_1=[T_q-F'_q]_Q$，对 $t\ge0$ 置 $R_2=[T_q-F_q]_Q$。则
$$
 \begin{aligned}
  \left|\int_0^\infty e^{-c_1\lambda r} R_1(-r,y)\,dr\right|
       &\le C_\theta Q^{-e}(\lambda^{-1}+\lambda^{-2}),\\
  \left|\int_0^\infty e^{-c_2\lambda r} R_2(t,-r)\,dr\right|
       &\le C_\theta Q^{-e}(\lambda^{-1}+\lambda^{-2}),
 \end{aligned}                                                       \tag{5}
$$
其中 $\lambda>0$，$c_1=-i e^{i\theta},\ c_2=-i e^{i(\pi-\theta)}$。两者实部均为 $\sin\theta>0$。确实前稿对平滑化的变换给出因子 $|z+i|/|z|^2$。撤平滑的 $N$ 阶 Taylor 估计由
$$
     \int_0^\infty (\lambda r)^{N+1}
                      e^{-(\sin\theta)\lambda r/2}\,dr\le C_{N,\theta}/\lambda
$$
多付 $\lambda^{-1}$ 即可。故同一组平滑参数对全部 $\lambda$ 有效。

在第一块上 $t=-r<0,\ y>0$。将 $a=t+ly$ 作为积分变量，有
$$
   h(-r,y)=
       \int_0^\infty f(a)
           \frac{y^{n-1}(a+r)^m}{(a+r+y)^{m+n}}\,da .
$$
把 $(a+r)^m=((a+r+y)-y)^m$ 展开，每一项对 $r$ 用
$$
       (r+d)^{-j}
         =\frac{c_1^j}{(j-1)!}
                \int_0^\infty \lambda^{j-1}e^{-c_1\lambda(r+d)}
                       \,d\lambda\quad (d>0,\ j\ge1).
$$
故 $h(-r,y)=\int_0^\infty e^{-c_1\lambda r}K_1(y,\lambda)\,d\lambda$，且
$$
       \|K_1(\,\cdot,\lambda)\|_{L^1(dy)}
           \le C\lambda^{-1}\min(\lambda^k,e^{-c\lambda}) .
                                                                    \tag{6}
$$
事实上各项为常数乘
$(\lambda y)^{n+j-1}e^{-c_1\lambda y}\int f(a)e^{-c_1\lambda a}\,da$，$0\le j\le m$。在小 $\lambda$ 用消矩，大 $\lambda$ 用 $f$ 支在正紧段。

在第二块上 $t>0,\ y=-r<0$，同样得到
$$
    h(t,-r)=
         \int_0^t f(a)
            \frac{r^{n-1}(t-a)^m}{(r+t-a)^{m+n}}\,da .
$$
这次把 $r^{n-1}=((r+t-a)-(t-a))^{n-1}$ 展开，按 $c_2$ 的射线展开分母。于是
$$
    h(t,-r)=\int_0^\infty e^{-c_2\lambda r}
                                     K_2(t,\lambda)\,d\lambda,\qquad
    \|K_2(\,\cdot,\lambda)\|_{L^1(dt)}
          \le C\lambda^{-1}\min(\lambda^k,1).                      \tag{7}
$$
具体每项为 $f$ 与
$\mathbf1_{s>0}(\lambda s)^{m+j}e^{-c_2\lambda s}$ 的卷积乘常数，$0\le j\le n-1$。通常的一次范数给第二个上盖。在小 $\lambda$ 将 $f=\varphi^{(k)}$ 的导数移至卷积核。$m\ge k$，原点无额外项，所得一次范数至多 $C\lambda^{k-1}$。

对固定 $i,Q$，$R_1,R_2$ 有界，(6)–(7) 再乘 $1/(\lambda\sin\theta)$ 可积，故可换序。利用 (5)，得到
$$
      \left|\int_{t<0,\ y>0} R_1 h\right|
         +\left|\int_{t>0,\ y<0}R_2 h\right|
                        \le C_{w,f,\theta} Q^{-e}.
                                                                    \tag{8}
$$
在正正象限用前稿 (2)。因 $h$ 在负负象限为零，(4)、(8) 给出 (1) 左端积分本身的模至多
$$
          C_{w,f,\theta}\big(Q^{-e}+Q^2 h_i^{2-\gamma}\big) .
$$
先送 $i\to\infty$ 再送 $Q\to\infty$ 即得 (2) 所列权的结论。

## 任意斜率窗

固定 (2) 中的两个整数，以 $z=l/(1+l)$ 作紧化。把一枚给定 $C_c^\infty$ 权除以 (2)，得到 $z\in[0,1]$ 上在端点附近为零的光滑函数。可在至二阶导数一致范数用多项式逼近，先逼近二阶导数再积分并加回两个常数即可。每个单项式乘回 (2) 仍是同类权。由 (3) 后的同一 $H^2$ 上盖，测试的 $L^1$ 误差由该一致范数控制。$\mathcal F_i$ 一致有界，故先取列极限再改善权的逼近，证明 (1)。

这里严格小于半阶的条件只用于选择非空的射线角。它并不要求在整段上半平面都有 Laplace 变换的一致收敛。仍须从这些斜线约束回到两份异侧算子的联合局域性，或另行排除 (1) 允许的记录。
