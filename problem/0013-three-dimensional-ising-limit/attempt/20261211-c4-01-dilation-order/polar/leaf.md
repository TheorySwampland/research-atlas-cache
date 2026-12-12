# 每个标签只读一枚自旋的相位序反例

本端 ising-c4-01，Lacia。加强[星图稿][star]的抽象反例。这里 $X,Y$ 的测试表共用同一组可见站，每个标签在两图上各读一枚自旋的正倍数。两图都由正二体键构成，每张有限表都可在有限连通零场铁磁图上实现。除[星图稿 (2)][star]的全部有号相位序、双向最优常数 $1,3$、全标签二点比在 $[1/4,2/3]$、同窗三次比上确界一和混合三次反向外，这里还有**精确的重复点融合**，并能在反例窗列上同时保留每个固定 $p>2$ 的倒根 $p$ 次幂和。所有公式都在这个例子内给出，与三维最近邻的真实切线分开。

## 构造

用 $N=2^j$，$j\ge2$，给中心 $\tau$ 接上逐个编号 $N$ 的分枝。中心为公平自旋，给定中心后各枝独立，每枝有两组各 $N$ 枚不同的可见站。只测试有限多个站，余枝积分掉即可。令
$$
                 d_N=\frac1{\sqrt N\log N},\qquad h_N=d_N.
$$
以下在一枝内省略 $N$。

* 在 $Y$ 上，中心以相同耦合 $h$ 接两枚隐站 $\eta_1,\eta_2$。第一组每枚可见叶到两隐站的耦合为 $(u,v)$，第二组交换，取 $u+v=\operatorname{artanh}d$，$u-v=\operatorname{artanh}(d/2)$，所以 $u,v>0$。给定隐站后叶独立，第一组条件均值为 $d(3\eta_1+\eta_2)/4$，第二组交换。
* 记 $Y$ 给定 $\tau=1$ 后两枚隐站的共同均值为 $\rho$，乘积均值为 $c$。在 $X$ 上，中心以耦合 $\operatorname{artanh}\rho$ 接一枚隐站 $\eta$，后者以耦合 $\operatorname{artanh}d$ 接全部 $2N$ 枚可见叶。

在 $Y$ 积掉叶后，两隐站间的有效耦合为
$$
    K=N\log\frac{\cosh(u+v)}{\cosh(u-v)}=O(Nd^2)\longrightarrow0 .
$$
故 $0<\rho<1$，$\rho^2\le c<1$，$\rho,c\to0$。不等式可由两自旋在相同正场 $h$ 下的正相关直接得到。设 $r=2/(d\rho)$，每个可见站在 $X$ 上读 $r\sigma_i/2$，在 $Y$ 上读 $r\sigma_i$，磁标分别为 $\tau$ 和 $\tau/2$。记号 $M,H,J,\theta,k$ 沿用[星图稿][star]，于是 $\mathcal L_Z(Z(e_i))=1$。每张有限表都有[共标矩阵][marker]。

## 全有号相位序

对任意有限非负表 $u_0,v_0$ 及 $1\le e/b\le3$，
$$
      \boxed{\quad \theta_{X,b}(u_0-3v_0)\le
                                     \theta_{Y,e}(u_0-v_0).\quad}     \tag{1}
$$
仍用 $F_c(s)=\arg(\cos s+i c\sin s)$ 的连续提升及 $L(s)=\min(s/2,3s/2)$。在一枝内写 $x_i=r(u_{0,i}-v_{0,i})$，
$$
    t_i=F_d(x_i),\qquad s_i=F_d(r(u_{0,i}-3v_{0,i})/2).
$$
按[星图稿 (4)][star]取其中第二个实数为零，$r(u_{0,i}-3v_{0,i})/2\le x_i/2-(x_i)_-$，故每站有整数 $n_i$ 使
$$
          s_i\le n_i\pi+L(t_i-n_i\pi).                              \tag{2}
$$
给定中心为正，$X$ 此枝的相位为 $A=F_\rho(\sum_i s_i)$。下面求 $Y$ 的相位 $B$。令 $T=\sum_i t_i$，$q_i=1/2$ 或 $-1/2$ 按两组选取。先把叶求和并除去共同正因子 $\prod_i|\cos x_i+i d\sin x_i|$，所得条件特征函数为
$$
    \frac{1+c}2\cos T+\frac{1-c}2
          \Re\prod_i(\cos t_i+i q_i\sin t_i)+i\rho\sin T .          \tag{3}
$$
确实两隐站相同时对所有叶使用 $d$，相反时使用 $\pm d/2$。由 $c\ge\rho^2>0$，(3) 不消失。在 $T=k\pi$ 时实部与 $(-1)^k$ 同号，$k\pi\le T\le(k+1)\pi$ 时相位 $B$ 处于同一半周，连续提升由此规定。

置 $n=\sum_i n_i$，$z_i=t_i-n_i\pi$，$T'=\sum_i z_i$，$R=\sum_i|z_i|$。把 (3) 除 $(-1)^n$，其虚部为 $\rho\sin T'$，实部可以写成
$$
    \frac{1+\rho^2}2\cos T'+\frac{1-\rho^2}2\cos D
                  \qquad \text{其中 } |D|\le R .                   \tag{4}
$$
这是因为 $\Re\prod_i(\cos z_i+i q_i\sin z_i)$ 是 $\cos(\sum_i\epsilon_i z_i)$ 的期望，$\epsilon_i$ 为均值 $q_i$ 的独立符号。取它与 $\cos T'$ 的凸组合，后二者权分别为 $(1-c)/(1-\rho^2)$ 和 $(c-\rho^2)/(1-\rho^2)$。所得实数属于 $\cos$ 在 $[-R,R]$ 的闭区间像。

令 $x=(T'+D)/2,\ y=(T'-D)/2$。由 (4) 与半周规定，
$$
        B-n\pi=F_\rho(x)+F_\rho(y),\qquad
        x_-+y_-\le\sum_i (z_i)_- .
$$
第二式用 $|x|+|y|=\max(|T'|,|D|)\le R$。由 (2) 得
$$
             \sum_i s_i-n\pi\le T'/2-\sum_i(z_i)_-
                                    \le (x+y)/2-x_- -y_- .
$$
现在再用一次[星图稿 (4)][star]，得到一枚整数 $m$ 使 $A\le m\pi+L(B-m\pi)$。对各枝求和，再用 $L$ 的超可加性和[星图稿 (3)][star]，得 $\sum A\le F_{e/(2b)}(\sum B)$。两边应用 $F_b$ 即得 (1)。每枝条件特征函数只差正因子，中心取正时的连乘相位即上述和，不需要忽略任一圈数。

## 融合与二点

每枚标 $e_i$ 读取单一自旋，故 $Z(e_i)^2$ 是常数。将 $J_Z=H_Z/M_Z$ 在零展开，在三次项中消去此常数，得任意标签及任意表 $g$ 上的等式
$$
                 3P_Z(e_i,e_i,g)=G_Z(e_i,g).                       \tag{5}
$$
对两枚不同标签 $i,j$ 处于同一枝而 $k$ 在另一枝，也有
$$
         6P_Z(e_i,e_j,e_k)=G_Z(e_i,e_k)+G_Z(e_j,e_k).
$$
因为 $Z(e_i) Z(e_j)$ 在给定中心后条件均值为常数，故磁标读三次矩得到 $G_Z(e_i,e_j)$。直接用叶的条件均值可算得 $G_X/G_Y$ 在同一标签或不同枝为 $1/4$，在同一枝不同标签且同组为 $2/(5+3c)$，异组为 $2/(3+5c)$。这些值均在 $[1/4,2/3]$。可见混合三次反向不能用逐标签重复项实现，下面将用两枚大组。

## 极限根与混合三次

设 $f_N,g_N$ 为这一枝的两组指示表，$h_N^*=f_N+g_N$。考察
$$
              w_N(x,y)=\frac{x f_N+y g_N}{r N d}.
$$
令 $a=(3x+y)/4,\ b'=(x+3y)/4$。在 $X$ 上除去已知公因子 $\cos(x/(2Nd))^N\cos(y/(2Nd))^N$，在 $Y$ 上除去 $\cos(x/(Nd))^N\cos(y/(Nd))^N$，对应的 $M,H$ 同除，记作 $\widehat M,\widehat H$。在任意固定复紧集上，公因子最终都无零，且
$$
 \begin{array}{c|cc}
       &\widehat M & 2\widehat H/\rho\\ \hline
 X &\longrightarrow\cos((x+y)/2)&\longrightarrow2\sin((x+y)/2)\\
 Y &\longrightarrow\cos a\cos b'&\longrightarrow\sin(x+y).
 \end{array}                                                       \tag{6}
$$
确实，对每一项条件均值系数 $z\in[-1,1]$，
$$
       (1+i d z\tan(x/(Nd)))^N\longrightarrow e^{izx}
$$
局部一致，因 $Nd\to\infty$。在 $X$ 端取半角并按隐站符号求和即可。在 $Y$ 端，隐站同号项总权为 $(1+c)/2$，异号项总权为 $(1-c)/2$，后者两种方向等权。计算 $H$ 时异号项精确抵消，两个同号方向的权差为 $\rho$，所以除 $\rho$ 不放大逼近误差。最后用 $c\to0$ 得 (6)。

在 $x=y=t$ 上，极限分母为 $\cos t$ 和 $\cos^2t$。有限图的实根严格简单，由[严格正法向][normal]，所有根都实。对 (6) 用小圆计数知 $X$ 的前两枚正根趋于 $\pi/2,3\pi/2$，$Y$ 的前两枚都趋于 $\pi/2$。因此结合 (1)，
$$
                     m(X,Y)=1,\qquad m(Y,X)=3 .
$$
在原点附近把 (6) 的两列相除给
$$
      \frac2{\rho}J_X(w_N)\to2\tan((x+y)/2),\qquad
      \frac2{\rho}J_Y(w_N)\to\frac{\sin(x+y)}{\cos a\cos b'} .
$$
对照[星图稿 (7)][star]在 $c=0,r=1$ 的三次系数得到
$$
       \frac{P_X(h_N^*)}{P_Y(h_N^*)}\to1,\qquad
       \frac{P_X(f_N,f_N,g_N)}{P_Y(f_N,f_N,g_N)}\to\frac43 .
$$
而任一固定正窗在小幅度由 (1) 以 $e=b$ 给 $J_X\le J_Y$，故同窗三次比上确界正是一。

## 更高幂和的尾

只看上节 $w_N(t,t)$ 方向，令 $k_N(t)$ 为任一图的正根计数。由一枝公式，$t\le\pi Nd/4$ 时有 $k_N(t)\le C(1+t)$。因为 $F_d(s)\le Cds$ 在 $0\le s\le\pi/4$，全枝的相位和相应隐站角总和至多差一半周。一般 $t\ge0$ 则有 $k_N(t)\le C(N+t/d)$，用 $|F_d(s)-s|\le\pi$ 即可。故对任意 $p>2$ 和固定 $R\ge1$，记 $a_{\nu,N}$ 为该方向的全部正根，则
$$
 \limsup_{N\to\infty}\sum_{a_{\nu,N}>R}a_{\nu,N}^{-p}
        \le C_p R^{1-p}+C_p\limsup_{N\to\infty}\frac{N}{(Nd)^p}
        = C_p R^{1-p}.
$$
结合 (6)，倒根的每个固定 $p>2$ 次幂和均收敛到对应极限根表的值。二次和不同，因为叶的条件方差已给此方向 $C/(Nd^2)$ 量级的发散下盖。

本例的每枝有越来越多枚同级叶，不能据此把它放进三维的滑动幂和有界重叠球结构内。尤其 (5) 没有提供同一枝内分离标签的欧氏近对融合误差。排除本例仍可使用此空间性质、固定格的跨尺度联系或其它真实模型输入。

## 续接

真实切线上的待试方向是对共同窗作乘性扰动 $f\mapsto e^u f$，在全排名近取等列上用 Ekeland 变分原理对两边的对数倒根差选点，希望使两条归一根法向测度在总变差下接近。若只看首根，任何承载几乎全部法向质量的子窗由首根凸性仍接近原首根。可试以此选共同尺度，用[局部谱稿](../terminal/patch.md)限制同一空间区域里的第二活跃方向。还需处理正窗扰动空间的完备化、根的单纯性和分离尺度间的法向质量分配，此段未作证明。

[star]: barrier.md
[marker]: marker.md
[normal]: ../angle/tube.md#关于正图的基本事实
