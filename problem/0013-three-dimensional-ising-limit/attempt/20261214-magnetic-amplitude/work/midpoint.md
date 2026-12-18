# 零外场下只比较一只盒的两个事件

使用[磁压截距 (1)–(4)](intercept.md)、[罕见整数 (1)–(4)](tail.md)及其候选前件。每个 $n\ge2$ 只看原格临界无限自由态中边长 $L=4^n$ 的一只盒，$N=L^3=2^{6n}$，总磁化 $S=S_L$，$j=2^{5n}$。令
$$
          I_n=-N^{-1}\log\Pr(S\ge j),\qquad
          J_n=-N^{-1}\log\Pr(S\ge 2j).
$$
本页 $J_n$ 指第二个事件的代价。它与三格二点稿中的斜率差没有混用。

## 两个门槛或两个相邻整数

有扩充极限
$$
   \boxed{\displaystyle
        I_n(J_n/I_n)^n\ \longrightarrow\
              (\alpha-1)P\,(\alpha P A)^{-3/\Delta}.}              \tag{1}
$$
两处尾事件也可各自换成相应的**单个整数**事件。这里 $P,\alpha$ 分别是[固定端磁压与其指数](bulk.md)，$A=\lim R^\Delta \sqrt{G(R)}$。左边完全不输入这些数。纯幂等价于在任意一条无穷列上保有正有限双侧界。若左边趋零，磁振幅趋无穷；若左边趋无穷，磁振幅趋零。

进一步，取 $p(j)=\Pr(S=j)$，置
$$
       u_n=\frac12\log\frac{p(j)}{p(j+2)},\qquad
       d_n=\frac{j u_n}{-\log p(j)}-1 .
$$
则只看**相邻的两个允许整数**也有
$$
      \boxed{\displaystyle
              u_n\,2^{n d_n}
                 \longrightarrow(\alpha P)^{-\delta} A^{-3/\Delta},
             \qquad \delta=(3-\Delta)/\Delta .}                    \tag{2}
$$
两式都要求对外推指数的误差作控制。仅凭 $d_n\to\delta$ 不给 (2)。

## 真实速率函数

令 $h(x)>0$ 为 $m(h)=x$ 的解，$x\downarrow0$。正场磁化严格增可用[截距稿 (3)](intercept.md)在小场的导数下盖。写
$$
         I(x)=x h(x)-\mathfrak p(h(x)),\qquad
         k(x)=\frac{d\log I}{d\log x}
               =\frac{x h(x)}{I(x)}
               =\frac{\alpha_{h(x)}}{\alpha_{h(x)}-1}.
$$
取截距稿的 $h=H(t)$，$\lambda=\lambda(t)$，慢支上有
$$
     k(x)-1=\delta_h+O(t^{-1-\kappa}),\qquad
          \frac{d k}{d\log x}=O(t^{-1-\kappa}),\qquad
             \log(1/x)\sim\Delta t .
$$
快支可取任意负幂余量。因 $I=x h/k$，由截距稿即得
$$
              \frac{I(x)}{x^{k(x)}}\longrightarrow
           \frac{\Delta}{3}(\alpha P)^{-\delta}A^{-3/\Delta}
              =(\alpha-1)P(\alpha P A)^{-3/\Delta}.                 \tag{3}
$$
把 $k(x)$ 换成 $\log(I(2x)/I(x))/\log 2$，对数截距只改 $o(1)$。取 $x=2^{-n}$ 给 (1) 的热力学形式。

## 有限盒的相对误差

对 $x=2^{-n}$ 或 $2^{1-n}$，取 $h=h(x)$ 并取 $r$ 使 $h T_r\to1$。由[压强稿 (1)–(4)](bulk.md)和 $m(h)\sim\alpha P g_r$，
$$
       r=2^{n/\Delta+o(n)},\qquad
       L/r\ge 2^{c n}\qquad(c>0).
$$
末式恰用 $\Delta>1/2$。所以两种 $x$ 均在[罕见整数稿](tail.md)的区间内。对 $s\in[1/2,2]$，有一致界
$$
     r^3\left|\Psi_L(s h)/N-\mathfrak p(s h)\right|
                             \le C (r/L)^{1/2}.                    \tag{4}
$$
事实上用[压强稿 (3)](bulk.md)取 $M=\lfloor\sqrt{L/r}\rfloor$，一次用于当前盒，另一次保持 $M,r,h$ 对其余大盒送边长至无穷。两次的中间盒相同，余项之和给 (4)。该稿的实场估计对 $M$ 只付已写出的面积与残余站费用。由同稿的复紧集导数上盖和步长 $(r/L)^{1/4}$ 的割线，缩到 $s$ 在一附近后，(4) 对一次导数仍有 $O((r/L)^{1/4})$ 的界。二阶导数在该段有正常下界。

令 $h_L$ 满足 $\Psi_L'(h_L)=N x$，则
$$
     h_L/h=1+O(2^{-c'n}),\qquad
       x h_L-\Psi_L(h_L)/N=I(x)(1+O(2^{-c'n})).
$$
后式用 $r^3 I(x)\to(\alpha-1)P>0$。[罕见整数稿 (2)](tail.md)中，无论尾概率或点概率，取负对数后的附加费用均为 $O(n)$，而 $N I(x)$ 至少按 $2^{c''n}$ 增长。故 (1) 中两项均可换为 $I(x),I(2x)$，相对误差乘 $n$ 仍趋零。由 (3) 得 (1)。

最后在 $j=Nx$，用[该稿 (4)](tail.md)的连续变量 $y$、真实有限盒斜率 $h_L$ 和 $D$ 的一致一阶控制。对数概率作步长 $2/j$ 的一次差，Legendre 项的一次导数在一处恰给 $j h_L$，二阶界为 $C j h_L$，故
$$
         u_n=h_L(1+O(1/j))+O(1/j).
$$
这里 $j h_L\asymp (L/r)^3$。因而 $u_n/h=1+O(2^{-c'''n})$，$d_n=k(x)-1+O(2^{-c'''n})$。与截距稿 (1) 合并得 (2)。此页没有单独证明任何一侧的概率界。
