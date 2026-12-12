# 没有隔离窗时的区间质量

采用[每枚切线上的图公式](fiber.md)与[联合密度稿的两个导数](rank.md#两种导数)。以下取任意指定的实际切线，在内部偶扇区取位置概率 $p$ 的有限谱控制测度 $\sigma$。物理质量仍用 $M$。本页的区间质量一律是标量概率 $p$ 的值。

## 结论

任取整数 $n\ge1$，令 $\mathcal O=\{y\in\mathbb R^n:y_1<\cdots<y_n\}$。定义
$$
     W_i(p,y)=p(({-}\infty,y_i)),\qquad
     U_y=\{p:0<W_1(p,y)<\cdots<W_n(p,y)<1\}.
$$
则
$$
   \boxed{\qquad
       \text{对 Lebesgue 几乎处处的 }y\in\mathcal O,\qquad
        W(\cdot,y)_*(\mathbf1_{U_y}\sigma)\ll\mathcal L^n .
    \qquad}                                                         \tag{1}
$$
特别是由这些端点划出的 $n+1$ 块都有正质量时，前 $n$ 块的质量联合绝对连续。可在结论中自由指定各端点的开闭。这里不假设端点左右有间隙，允许纯原子、连续和混合的 $p$。固定 $y$ 处的零测集可随 $y$ 变化。

## 可测的速度与质量变化

按[联合密度稿 (3)–(4)](rank.md)取 $u,\nu,\nu_0,\pi$。其中 $\nu$ 是 $u$ 在位置概率空间上的谱测度，$\pi(dp,dx)=\nu(dp)p(dx)$。仍以 $G(f)$ 表 $\int f\,dp$。有一列实导子 $V$，每份配有 $v=v_V(p,x)\in L^2(\pi)$，$r=r_V(p,x)\in L^\infty(\pi)$ 与 $c_V\in L^2(\nu_0)$，在光滑柱函数上取
$$
        V G(f)=\int(v f'+r f)\,dp,\qquad
              \int V H\,d\nu=\int H c_V\,d\nu_0 .                 \tag{2}
$$
它们在柱表达式上满足一阶链式法则。具体取以下两族，带横线表示在 $p$ 下平均。

* $R_j$ 用 $v=k_j-\bar k_j$，$r=0$，$k_j$ 在 $L^2(\pi)$ 中稠密。
* $T_g$ 用 $v=xg'-g+G(g)-b_g+\bar b_g$，$r=G(g')-g'$。$g$ 取光滑紧支的可数稠密表，$b_g$ 见联合密度稿 (4)。这里利用
  $$
        B(f,g)=\int \big((xg'-g+G(g)) f'+(G(g')-g')f\big)dp .
  $$

对 $R_j$ 可要求更具体的一点。在任一预定的可数有界光滑紧支函数表中，每枚 $h(x)$ 都有一列 $k_j(p,x)$ 在 $L^2(\pi)$ 中以平方误差可和的速度逼近。故对 $\pi$ 几乎每个 $(p,x)$，相应速度趋于 $h(x)-G(h)$，可同时用于可数表。取能稠密逼近各紧支函数的表即可。

## 穿过移动端点的项

取 $\chi$ 实光滑非减，在 $(-\infty,-1]$ 上为零，在 $[1,\infty)$ 上为一。先用
$$
 W_i^\epsilon(p,y)=\int\chi((y_i-x)/\epsilon)p(dx).
$$
在 (2) 中可使用此剖面。对每个固定 $\epsilon>0,y$，乘上逐步扩大的紧窗再极限，函数和一阶导数逐点收敛且一致有界，(2) 两侧可支配收敛。令 $h(p)$ 为固定实光滑有界柱函数，$\varphi\in C_c^\infty(\mathbb R^n)$。代入 $h\,\varphi(W^\epsilon)$，得
$$
 \int h\sum_i (\partial_i\varphi)(W^\epsilon)
                 V W_i^\epsilon\,d\nu
          =\int\varphi(W^\epsilon)
                             \{h c_V\,d\nu_0-(Vh)\,d\nu\}.          \tag{3}
$$
对 $y$ 乘 $\eta\in C_c(\mathcal O)$ 后按 $dy$ 积分。以下使用关于 $(p,y,w)$ 的局部有限测度，其中 $w\in[0,1]^n$ 是输出坐标，计算均可先把 $y$ 限到紧盒。记
$$
        d\beta=d\nu(p)\,dy\,\delta_{W(p,y)}(dw),\qquad
        a_i(p,y)=\int_{x<y_i}r(p,x)p(dx).
$$
当 $\epsilon\downarrow0$，右侧直接把 $W^\epsilon$ 换为 $W$，因为对每份概率只有可数个原子端点。左侧中由 $r$ 来的项是对 $\beta$ 积分 $\eta h\,\partial_i\varphi(w)\,a_i$。

对左侧 $v$ 的项，定义另一份正测度 $\beta_i$。先按
$$
          d\nu(p)\,p(dx)\,dy_{\widehat i}\,dt,\qquad 0<t<1
$$
积分，将 $y_i=x$ 代入，限在 $y\in\mathcal O$。其余 $n-1$ 个 $y$ 坐标用 Lebesgue 测度。令
$$
      w_j=W_j(p,y)\quad(j\ne i),\qquad
      w_i=p(({-}\infty,x))+t\,p(\{x\}).
$$
将这些变量推到 $(p,y,w)$ 即定义 $\beta_i$。则 $v$ 项的极限是对 $\beta_i$ 积分 $-\eta h\,\partial_i\varphi(w)\,v(p,y_i)$。确实在 $\partial_x\chi((y_i-x)/\epsilon)$ 对应的那份积分中令 $y_i=x+\epsilon s$，得到 $-\chi'(s)ds$。此时第 $i$ 坐标趋于 $p(({-}\infty,x))+\chi(s)p(\{x\})$，其它坐标几乎处处收敛。由 $v\in L^1(\pi)$ 和紧盒截断可用支配收敛。最后 $\chi'(s)ds$ 通过 $\chi$ 正好推到 $(0,1)$ 上的均匀测度。保留这一项可避免错把指示函数的导数当零。

## 有测度散度的行

令 $\gamma=\beta+\sum_i\beta_i$。在该空间中记
$$
       Z_{V,i}=a_i\,\frac{d\beta}{d\gamma}
                     -v(p,y_i)\,\frac{d\beta_i}{d\gamma}.
$$
把行测度 $h Z_V\,d\gamma$ 推到 $(y,w)$。按 (3) 的极限，此行对 $w$ 变量的散度是一份局部有限测度，来自 (3) 右侧及散度的负号。取 $h$ 遍历一份生成概率空间 Borel 结构的可数有界实光滑柱函数代数，含常数。可取有理系数表，随后任取实线性张成。

下面将[联合密度稿的矩阵散度论证](rank.md#推向有限维的散度)用于固定的 $y$。说明如何处理可能对 $dy$ 奇异的辅助测度。把 $\gamma$ 的推前、所有行测度及其散度按 $y$ 分解到共同的参考正测度 $\kappa$ 下。在每个有界盒，可用 $dy$ 加这些测度的总变差边缘的可和加权和，权取足够小的正数。先保留 $(p,y,w)$ 对 $\gamma$ 分解。因 (3) 允许任意 $\eta$，再取可数稠密 $\varphi$，在 $\kappa$ 几乎每个 $y$ 处各行对 $w$ 都有测度散度。设 $\gamma_y$ 是分解到的 $(p,w)$ 测度，$\theta_y$ 为 $w$ 边缘。以任意 $n$ 行组成矩阵，按 [De Philippis 与 Rindler 的定理 1.1 及注 1.3](https://arxiv.org/pdf/1601.06543#page=2)，在 $\theta_y$ 相对 $dw$ 的奇异部分，密度矩阵秩不足 $n$。以可数 $h$ 分开 $p$ 变量后，如联合密度稿，对该奇异部分原像上的 $\gamma_y$ 几乎每点，
$$
                          \operatorname{span}\{Z_V\}_V
                                          \ne\mathbb R^n .          \tag{4}
$$
即使同一 $w$ 有许多来源，列入 $h$ 后仍可逐个 $p$ 检验。

## 原测度上的满秩

记 $p(dx)=a(p,x)dx+p_{\rm s}(dx)$，其中 $a$ 可联合可测地选取，例如取对称区间密度的极限，例外处补零。$\beta_i$ 相对 $\beta$ 的绝对连续部分密度正好是 $a(p,y_i)$。事实上来自 $a(p,x)dx$ 的质量几乎处处不是原子，故其 $w_i$ 仍为正常的 $W_i$。来自 $p_{\rm s}$ 的部分在 $(p,y)$ 上已经奇异，可用 $p((x-\epsilon,x+\epsilon))/(2\epsilon)$ 趋于无穷的集合支撑，按一维测度微分定理对 $p_{\rm s}$ 几乎处处成立。于是 $\beta$ 几乎处处的 $Z_V$ 与下列向量只差一份共同的严格正因子，
$$
           \left(a_i(p,y)-a(p,y_i)v(p,y_i)\right)_{i=1}^n .          \tag{5}
$$
密度为零处的乘积取零。

在 $U_y$ 上，若实向量 $c$ 消去所有 (5)，先用 $R_j$。对 $a(p,y_i)>0$ 的每个端点，按 (2) 后的可数逼近，$v(p,y_i)$ 可同时逼近 $h(y_i)-G(h)$。因此
$$
                 \sum_i c_i a(p,y_i)(\delta_{y_i}-p)=0 .
$$
因 $p(\{y_i\})=0$ 于 $\beta$ 几乎处处，逐点质量给 $c_i a(p,y_i)=0$。继而对 $T_g$，
$$
       0=\sum_i c_i a_i(p,y)
        =\int H(x)\big(G(g')-g'(x)\big)p(dx),\qquad
              H(x)=\sum_i c_i\mathbf1_{x<y_i}.
$$
可数表后用紧支逼近得此式对任意实光滑紧支 $g$ 成立。有限测度 $(H-G(H))p$ 有零分布导数，故必为零。$U_y$ 中每一块都有正质量，所以阶梯函数 $H$ 各阶取同一值，全部 $c_i$ 都为零。这和 (4) 不相容。由 $\beta\le\gamma$，$\beta$ 在 $U_y$ 的 $w$ 边缘按 $\kappa$ 几乎每个 $y$ 绝对连续。按 $dy$ 分解时只需除去 $d y/d\kappa$ 的正因子，此因子在 $dy$ 几乎处处为正。穷尽紧盒及图核中的可数稠密向量族即得 (1)。

**核验边界**　(1) 在端点的 Lebesgue 几乎处处成立，不能据此把端点取成随机支点，也不能把两个端点合并来读取单个非孤立原子的权重。与[平滑读数](rank.md)相比，本页额外使用移动端点的积分，保留了穿过原子时的整段均匀分布。
