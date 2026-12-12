# 同方差的全阶与逐频比较

采用[连续删键 (1)–(10)](transport.md)。两张同站集有限铁磁图 $A\ge H$ 按逐键比较，$v>0$。固定一条删键路径和各步的端点分配。写 $w=T_0(v)$，这里 $T_0$ 是初始强度趋零的一次近似。记
$$
             p_X(v)=-\log M_X(v),\qquad
             W^X_{2m}(v)=(-1)^{m-1}\kappa^X_{2m}(\sigma(v)).
$$

## 不改变方差的比较

有
$$
 \boxed{\quad
      G_A(v,v)=G_H(w,w),\qquad
      W^A_{2m}(v)\ge W^H_{2m}(w)\quad(m\ge2),\qquad
      F_A(v)\ge F_H(w).
      \quad}                                                       \tag{1}
$$
前两项特别指出，在这个专门的磁窗代换下，高阶不等式不需要再支付方差差。一般的 $w$ 依赖于 $v$，不能把 (1) 当成逐槽比较。

先看 $s\mapsto f_j(s)=T_j(sv)$ 在右半平面。它全纯、实部为正，且正实轴上的取值为正实。还在 $s=0$ 的邻域有奇的解析延拓。为说明最后一项，在输运微分方程 (10) 里令 $z(s_0)=s r(s_0)$，$s_0$ 为删键参数。则右侧除以 $s$ 后为
$$
    B_{ij}(s r)/s=L_{ij}(r)+O(s^2).
$$
$L$ 的解从严格正向量开始，各坐标均不减且有界，沿途 $(G r)_j$ 有统一正下界。在其紧轨道的小复邻域内，(5) 原式的分母 $m_j(s r)/s$ 连续延至 $s=0$ 并非零，分子 $(Q_{ij}(s r)-G_{ij})/s^2$ 解析。故右侧对小 $s$ 解析且为偶函数。有限时间常微分方程对参数的解析依赖给所述延拓，$f_j'(0)=w_j$。这一论证允许沿途有不连通图。

将右半平面旋至上半平面，令 $g_j(t)=\mathrm i f_j(-\mathrm i t)$。它在上半平面的虚部非负，在零附近解析且实轴上为实奇函数。按 Herglotz 表示，可写
$$
         g_j(t)=a+b t+\int_{\mathbb R}
                 \left(\frac1{x-t}-\frac{x}{1+x^2}\right)d\nu(x),
                 \qquad b\ge0,\quad \nu\ge0 .
$$
表示测度在原点附近为零，因该区间有实值解析延拓。也可把 Poisson 核在任一更小闭区间积分，左端虚部一致趋零，故测度在其内部为零。取原点奇次 Taylor 系数得
$$
                  g_j(t)=w_j t+\sum_{n\ge1} b_{j,n} t^{2n+1},
            \qquad b_{j,n}=\int x^{-2n-2}\,d\nu(x)\ge0 .           \tag{2}
$$
对小的正实 $t$，这正是 $T_{\mathrm i,j}(tv)$，由前一段的解析延拓及 (5) 知道。用 [t13t 删图稿 (2)–(3)](../../20261211-conformal-locality/choice/magnetic/delete.md) 的多变量非负系数展开，
$$
       p_A(tv)=p_H(g(t))\quad\text{逐系数不低于}\quad p_H(t w).
$$
二次项相同，得前两项。首根可以从 Lee–Yang 乘积的幂和取根得到，也可直接由 (3) 的速度夹逼知 $F_A(v)<1$ 时 $F_H(w)<1$，再用齐次性。非负窗的零坐标可按输运稿末节从上逼近。

## 共同传递群与均匀场

设两图同在有限站集 $V$ 上，对同一传递置换群不变，$N=|V|$，$\chi_X=\sum_y G_X(x,y)$ 不依赖 $x$。取线性删键路径，每条键两端平分速度。初值 $v=\mathbf1$ 时 $w$ 恒定，(1) 的方差式给 $w=\sqrt{\chi_A/\chi_H}\,\mathbf1$。于是
$$
        \boxed{\quad
           \frac{W^A_{2m}(\mathbf1)}{(N\chi_A)^m}
            \ge \frac{W^H_{2m}(\mathbf1)}{(N\chi_H)^m}
                           \quad(m\ge2).
            \quad}                                                \tag{3}
$$
$m=2$ 即零场总磁化的 Binder 累积量单调。类似地，首根倒数除以标准差非减。由 (1)–(3) 还知对任意实 $t\ge0$，
$$
    \log Z_A\left(\frac{t\mathbf1}{\sqrt{N\chi_A}}\right)
        \le \log Z_H\left(\frac{t\mathbf1}{\sqrt{N\chi_H}}\right).
$$
这是实流 $T\le T_0$ 和实正场的配分单调性。有限格环面同一尺寸下任意两个有序的最近邻耦合都可用这些式子。它们比较的是同一站集上不同耦合，并未直接比较两个环面尺寸。

## 平移不变有限环面

令 $V$ 为有限交换群，两图及路径平移不变，仍平分速度。在 $v=\mathbf1$ 处，$K=D T_0(\mathbf1)$ 是卷积算子。记 $G_X(x)=G_X(0,x)$，$k$ 是任一对偶群元素，$\widehat G_X(k)=\sum_x G_X(x)\overline{k(x)}$。有一个复合 Poisson 概率 $P$，使
$$
        \boxed{\quad
           \frac{\widehat G_A(k)}{\chi_A}
            \le |\widehat P(k)|^2\frac{\widehat G_H(k)}{\chi_H}.
             \quad}                                               \tag{4}
$$
所有频率同时比较。$G_X$ 正定，故右侧还有去掉概率因子后的上盖。$P$ 的跳跃测度由原始零场四点给出，具体如下。

以 $a_{ij}(s)$ 为分给 $j$ 的删键速度，按当前图 (9) 的 $L$ 置
$$
          D_s(j,y)=\sum_i a_{ij}(s) \partial_{v_y}L_{ij}(\mathbf1).
$$
各项非负，且只依赖于 $y-j$。因为 $D L$ 零次齐次，常向量轨道上的线性化满足 $\dot K_s=D_s K_s$。全体卷积算子交换，故 $K=\exp\int_0^1 D_s ds$。令 $\nu$ 为 $\int_0^1 D_s ds$ 的卷积核，$M=\sum_x\nu(x)$，则
$$
 K= e^M P*,\qquad
 P=e^{-M}\sum_{n\ge0}\nu^{*n}/n!,\qquad
 e^M=\sqrt{\chi_A/\chi_H}.
$$
最后一步由 $K\mathbf1=T_0(\mathbf1)$。对[输运 (4)](transport.md)作 Fourier 变换即得 (4)。任何从 $A$ 到 $H$ 的平移不变分段光滑有序路径都给一份可用上盖。这些路径得到的 $P$ 未必相同。
