# 两个整窗方向上的大磁荷反测

Lacia，ising-max-09。有限图候选反例。针对[分离一侧 (1)](separate.md)及 04 [沿程亏量 (1)][loss]的下一步。这里让两个整窗方向任意非负组合，在整个剂量正方形上保留 01 [交互 (1)][inter]、04 [混合导数 (1)][relay]和 01 [两盒 (2)–(3)][join]对应的数值估计。图为真实二体铁磁星图，磁标为非负线性读数。**不具有三维临界几何**。即使只在这张图上，把方向扩大到任意子窗也会失去所列下盖。

## 图与命题

取固定 $\gamma=1/16,\ \eta=\gamma/2,\ \kappa=\eta/\gamma=1/2$。令 $n$ 为趋无穷的正整数，$\delta=2^{-2n}$，
$$
    d_j=\delta\,2^{-j},\qquad a_j=\pi/2-d_j,\qquad -n\le j\le n .
$$
中心为自旋 $\sigma_0$，两组叶为 $\sigma_{A,j},\sigma_{B,j}$，中心之外没有其它连接。两组相应边的耦合双曲正切都为
$$
     l_j=\rho_n d_j\min\{(\delta/d_j)^\gamma,(d_j/\delta)^\eta\}.
$$
角表为 $t a+s b$，其中 $a$ 在第一组为 $a_j$，$b$ 在第二组也为 $a_j$，其余为零。取非负磁标
$$
       W=\sigma_0+\sum_{j>0} w_j(\sigma_{A,j}+\sigma_{B,j}),
                    \qquad w_j=d_j(\delta/d_j)^\gamma .
$$
$M(t,s)=E\cos\sigma(ta+sb)$，$J(t,s)=E[W\sin\sigma(ta+sb)]/M(t,s)$。以下 $C_{uv}=D_uD_v(-\log M)$，$J_u=D_uJ$，$J_{uv}=D_uD_vJ$，$u,v$ 为方向。把 $a,b$ 视作两个坐标单位向量。

选取下节指定的 $\rho_n\asymp1$ 后，全体充分大的 $n$ 都有 $F(a+b)<1$，而
$$
        J(1,0)=J(0,1)\asymp 2^{n\gamma}\longrightarrow\infty .
                                                                    \tag{1}
$$
对于 $0\le t,s\le1$，同一常数 $c>0$ 给全部 $u,v\in\mathbb R_+^2$
$$
 \boxed{\qquad
      C_{uv}\ge c\,\frac{J_u J_v}{(1+J)^2},\qquad
      J_{uv}\ge c\,\frac{J J_u J_v}{(1+J)^2} .
 \qquad}                                                            \tag{2}
$$
$u,v$ 分别为两个不同的坐标方向时，两式也有相应常数上盖。令 $x=J(t,0),\ y=J(0,s),\ e_n=2^{-n(1-\gamma)}$。当 $x+y$ 小于固定小常数时
$$
 \boxed{\begin{aligned}
    1-\frac{M(t,s)}{M(t,0)M(0,s)}
          &=xy\,\big[1+O(e_n+(x+y)^2)\big],\\
    J(t,s)-x-y
          &=xy(x+y)\,\big[1+O(e_n+(x+y)^2)\big].
 \end{aligned}}                                                     \tag{3}
$$
对两式左边和右边主项各取一次 $t$ 或 $s$ 导数，仍有相同相对误差。在导数主项为零处读作误差也为零。各正窗中至少 $1/2$ 的正倒根有 $O(n)$ 枚。故单凭这些方向信息，[对数根数型限制](joint.md)中的根数一次代价不能改为次线性。

## 精确读数

记 $c_j(t)=\cos(t a_j),\ b_j(t)=\sin(t a_j)$，并定义
$$
 \begin{aligned}
     R_j(t)^2&=c_j(t)^2+l_j^2 b_j(t)^2,\qquad
     \phi(t)=\sum_j\arctan(l_j\tan(t a_j)),\\
     L(t)&=\sum_{j>0}\frac{w_j(1-l_j^2)b_j(t)c_j(t)}{R_j(t)^2},
         &K(t)&=\sum_{j>0}\frac{w_j l_j}{R_j(t)^2}.
 \end{aligned}
$$
选择 $\rho_n$ 使 $\phi(1)=\pi/4-2^{-n\eta}$。存在唯一解且 $0<c\le\rho_n<1/10$。确实零处取零，单调严格，$d_j\cot d_j\to1$ 一致，两个几何级数的和有固定上界，而仅正 $j$ 的 $\sum_{j>0} 2^{-j\eta}$ 已趋于 $1/(2^\eta-1)>40$。故取 $1/10$ 时越过所需值。

给定中心为正，各叶独立。单叶特征函数为 $c_j+i l_j b_j$，插入本叶的比值是 $(l_j+i(1-l_j^2)b_j c_j)/R_j^2$。翻号后合并，置 $\Theta=\phi(t)+\phi(s)$，$H=1+K(t)+K(s)$，得到
$$
 \begin{aligned}
    M(t,s)&=\cos\Theta\prod_j R_j(t)R_j(s),\\
    J(t,s)&=L(t)+L(s)+H\tan\Theta,\qquad
    C_{ab}=\phi'(t)\phi'(s)\sec^2\Theta .
 \end{aligned}                                                      \tag{4}
$$
因 $\Theta<\pi/2$，首根断言成立。以下均在这一正方形内求导。三个函数 $\phi,L,K$ 的一、二阶导数都非负。对 $L$ 的一项写 $u=\tan(t a_j)$，除了正因子是 $u/(1+l_j^2 u^2)$。一阶导数除去 $a_j$ 为 $(1+u^2)(1-l_j^2 u^2)/(1+l_j^2u^2)^2$；对 $u^2$ 的导数为
$$
        \frac{1-3l_j^2-(3-l_j^2)l_j^2 u^2}{(1+l_j^2 u^2)^3}
                       \asymp1 ,
$$
因 $l_j u\le1/10$ 且 $l_j$ 小。$K$ 的对应函数为 $(1+u^2)/(1+l_j^2u^2)$，一阶导数除去 $a_j$ 是 $2u(1+u^2)(1-l_j^2)/(1+l_j^2u^2)^2$，在该区间仍递增。$\phi'$ 的各项为 $a_j l_j/R_j^2$。又
$$
                 -(\log R_j)''\asymp(1-t+d_j)^{-2}
$$
由 $-(\log R_j)'=a_j(1-l_j^2)u/(1+l_j^2u^2)$ 得到。

## 两段几何和

写 $p=1-t$，$X=1+x$，撇号指本组的 $t$ 导数。以下常数仅依所选指数。若 $p\ge\delta$，令 $D=d_{-n}$，
$$
     U=\sum_j l_j/(p+d_j),\qquad
     U_1=\sum_j l_j/(p+d_j)^2 .
$$
有
$$
 \begin{aligned}
     U&\asymp
      \begin{cases}
        (\delta/p)^\gamma,&\delta\le p\le D,\\
        \delta^\gamma D^{1-\gamma}/p,&D\le p\le1,
      \end{cases}
     & U_1&\asymp U/p,\\
     \phi&\asymp t U,\qquad \phi'\asymp U_1,\qquad
     L\lesssim t\delta/p,\qquad L'\lesssim\delta/p^2,\\
     K(0)&\lesssim\delta^2,\quad
     K-K(0)\lesssim t^2\delta^2/p^2,\qquad
     K'\lesssim t\delta^2/p^3 .
 \end{aligned}                                                      \tag{5}
$$
首行把 $j\le0$ 按 $d_j$ 在 $p$ 的两侧求几何和，接近 $p$ 的项定价，$p>D$ 时用最大项。$j>0$ 的总键权及总 $w_j$ 均为 $O(\delta)$，且 $\sum w_j l_j\lesssim\delta^2$。$c_j\asymp p+d_j$，$b_j\asymp t$，即得其余式。故 $x\asymp tU,\ x'\asymp U_1$，且 $X\asymp1$。在 $p=\delta$ 处，$\phi$ 和 $\pi/4-\phi$ 均有正下盖，前者保留 $j=0$，后者只需在 $[\delta/2,\delta]$ 的 $p$ 区间积分同一项的导数。

若 $p<\delta$，令 $l=p+d_n,\ A=(\delta/l)^\gamma$。则
$$
 \begin{aligned}
    \pi/4-\phi(t)&\asymp A^{-\kappa},&
                 \phi'&\asymp A^{-\kappa}/l,\\
    L&\asymp A,& L'&\asymp A/l,\qquad L''\asymp A/l^2,\\
    K&\asymp A^{1-\kappa},&
                 K'&\asymp A^{1-\kappa}/l .
 \end{aligned}                                                      \tag{6}
$$
确实 $j>0$ 的 $\phi'$ 和 $K$ 分别按
$$
       \sum \frac{\delta^{-\eta} d_j^{1+\eta}}{(p+d_j)^2},
             \qquad
       \sum\frac{\delta^{\gamma-\eta}d_j^{2-\gamma+\eta}}
                       {(p+d_j)^2}
$$
计算，$K'$ 在后一和内再除 $p+d_j$。$L,L',L''$ 分别按 $\delta^\gamma d_j^{1-\gamma}$ 除以 $(p+d_j)$ 的一、二、三次幂求和。两边几何和都由 $d_j\asymp l$ 的项定价，端点 $p<d_n$ 用 $d_n$。$j\le0$ 的 $\phi'$ 至多 $O(1/\delta)$。把 $\phi'$ 从 $t$ 积至一，另加 $2^{-n\eta}$，即得首项。由 (4) 有 $X\asymp A,\ x'\asymp A/l$，从而证得 (1)。

## 两个整方向

设 $t\ge s$，故 $X\ge Y:=1+y$。合并两段估计，
$$
  H\asymp X^{1-\kappa},\qquad
  \sec\Theta\asymp Y^\kappa,\qquad
  \phi'(t)\asymp x' X^{-1-\kappa},\qquad
  K'(t)\lesssim x' X^{-\kappa}.
$$
当 $X$ 大于充分大的常数时，最后一项有匹配下盖。$s$ 方向读 $Y,y'$。由 (4) 逐项求导，
$$
 \begin{aligned}
        J&\asymp x+y,\qquad J_a\asymp x',\qquad
        J_b\asymp y'(X/Y)^{1-\kappa},\\
        C_{ab}&\asymp x'y' X^{-1-\kappa}Y^{-1+\kappa}.
 \end{aligned}                                                      \tag{7}
$$
例如 $J_b$ 的最后一项 $H\sec^2\Theta\,\phi'(s)$ 已有此量级。$J_a$ 在 $X$ 大时用 $L'(t)$，有界时用 $\phi'(t)$。$J$ 的上盖在 $X$ 大时用 $H\tan\Theta\lesssim X^{1-\kappa}Y^\kappa\lesssim X$。再有
$$
        J_{ab}=\sec^2\Theta\,[K'(t)\phi'(s)+K'(s)\phi'(t)
                         +2H\tan\Theta\,\phi'(t)\phi'(s)] .
$$
当 $X$ 大，第一项已达 $x'y'X^{-\kappa}Y^{-1+\kappa}$，其余两项也不超过常数倍。$X$ 有界时用末项和 $\tan\Theta\asymp x+y$，上盖另用 (5) 及 $K'/x'\lesssim x$。这证明混合项的双向界。

同向时 $C_{aa}\ge c x'^2/X^2$，由 (4) 的 $-\log R_n$ 二阶项和 (5)–(6) 得到，$C_{bb}$ 同理，并有 $J_b/(1+J)\lesssim y'/Y$。$J_{aa}$ 在 $X$ 大时用 $L''(t)$，在 $X$ 有界时用 $2H\tan\Theta\,\sec^2\Theta\,\phi'(t)^2$。对 $J_{bb}$，$X$ 大时对应的正项至少为
$$
           c\,y'^2 X^{1-\kappa}Y^{-2+\kappa}
              \ge c\, y'^2 X^{1-2\kappa}Y^{-2+2\kappa}.
$$
这里用了 $\tan\Theta\asymp Y^\kappa$。$X$ 有界时与 $J_{aa}$ 同样处理。全部其余项非负。正线性组合即 (2)。

## 小荷区

令 $f=\tan\phi(t),g=\tan\phi(s)$，$K_0=K(0)$，$H=1+K(t)+K(s)$。有精确式
$$
 \begin{aligned}
    1-\frac{M(t,s)}{M(t,0)M(0,s)}&=fg,\\
    J(t,s)-x-y
        &=H(f+g)\frac{fg}{1-fg}
                  +(K(s)-K_0)f+(K(t)-K_0)g .
 \end{aligned}                                                      \tag{8}
$$
在 $x+y$ 充分小时只需 (5)。若 $t\le1/2$ 或 $p\ge D$，有 $\delta/(pU)\lesssim e_n$。若 $p\le D$，则 $t\ge1/2$ 且 $\delta/(pU)\lesssim x^{1/\gamma-1}$。由 (5) 得 $|x-f|\lesssim (e_n+x^2)x,\ |x'-f'|\lesssim(e_n+x^2)x'$，且 $K(t)-K_0\lesssim(e_n+x^2)x^2$，$K'(t)\lesssim(e_n+x^2)x x'$。另一边相同。代回 (8) 及其一阶导数得 (3)。

最后各组及合窗的磁变量绝对值至多 $C n$。配分在 $|z|\le4$ 上模至多 $e^{C'n}$，原点为一，Jensen 公式给 $|z|\le2$ 内的根数至多 $C'' n$。因而 (1) 确实有近根数指数级的大磁荷。

## 失效的逐叶比较

在零角取两边最小 $d_n$ 的两枚叶 $i,j$。$C_{ij}(0)=l_n^2$，而 $D_iJ(0)=D_jJ(0)\ge w_n$，故
$$
            \frac{C_{ij}(0)}{D_iJ(0)D_jJ(0)}
             \le (l_n/w_n)^2
             \lesssim 2^{-2n(\gamma+\eta)}\longrightarrow0 .      \tag{9}
$$
这违反将 (2) 首行扩大到单叶后的统一下盖。三维原格上 01 [交互 (1)][inter]对任意正方向都成立。这里的 $W$ 也没有被识别为三维真实远标。因而两整方向上的实际矩阵表示、射线全排名、混合下盖及低荷合并精度仍允许并存。它们单独不足以排除原格反例。新的测试至少应能检测 (9) 这类末层磁权错配，或使用这些输入以外的约束。

[loss]: ../../20261211-scale-information/gap/loss.md
[inter]: ../../20261211-c4-01-dilation-order/covariance/interaction.md
[relay]: ../../20261211-scale-information/gap/relay.md
[join]: ../../20261211-c4-01-dilation-order/rank/join.md
