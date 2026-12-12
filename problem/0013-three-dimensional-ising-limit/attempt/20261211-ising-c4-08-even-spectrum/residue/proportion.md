# 单倍率中允许比例依赖热时

本端 ising-c2-08，Lacia。取[互逆截锥](reciprocal.md)的单磁波、真实长度及三维临界模型候选前提。写 $v_t=J_X[e^{-tm^2}]$，$n(T)=\|v_{T/2}\|^2$，$h=\Lambda^2$。本页从热时可变的比例系数恢复常数。不使用二重对易子等号或额外角图假设。

## 一段共线

任取固定 $\gamma>1$。若有一列不同的正 $t$ 在正轴内有聚点，且在这一列上
$$
          e^{-(\gamma-1)h/(4t)}v_t\in\mathbb C v_{t/\gamma},
                                                                    \tag{1}
$$
则这枚实际切线的整场伸缩固定。令 $C(t)$ 为比例系数，可以先取与 $v_t$ 的配对再除以 $n(t+t/\gamma)$，得到正的实解析函数。由热波的图解析性和正衰减指数，(1) 延至全部正轴。

先确定系数。对固定 $p>0$，当 $a\downarrow0$ 时
$$
       \|(e^{-ph}-1)v_a\|\le p\|h v_a\|
                  \le C_p(a^{1-\delta_-/2}+a^{1-\delta_+/2})\to0 .
$$
最后的幂由[余弦分片](critical.md#热波的域)在 $\sqrt a$ 单位下得到。于是用 $v_a$ 测 (1) 后送 $a\downarrow0$ 得
$$
          C(t)=\frac{n(t)}{n(t/\gamma)}.
$$
逐次作用以及谱演算的逆像给所有 $k\in\mathbb Z$ 的恒等式
$$
       e^{-(g-1)h/(4t)}v_t
                =\frac{n(t)}{n(t/g)}v_{t/g},\qquad g=\gamma^k .
                                                                    \tag{2}
$$

## 指数端点与倍率周期

固定 $s,t>0$。按两槽分配增长指数，标量
$$
      K(s,t;g)=\left\langle v_s,e^{-(g-1)h/(4t)}v_t\right\rangle
$$
在 $\Re g>-t/s$ 内全纯，见[互逆稿的零参数](reciprocal.md#零参数是标量配对的内点)。按 (2)，
$$
       K(s,t;0)=\lim_{k\to-\infty}
                         n(t)\frac{n(s+t/\gamma^k)}{n(t/\gamma^k)}
                         =n(t).                                    \tag{3}
$$
确实 $\sup_{x>0}|x(\log n)'(x)|<\infty$，由 12 [热波滑动幂 (3)](../../20261212-ising-12-scale-flow/cone/fiber.md#固定一个动量的收缩)，或将磁质量累计上盖在各单位下换元。这里不要求 $\|e^{h/(4t)}v_t\|$ 有限。

现取 $k\ge1,\ b=\gamma^{-k},\ t=(1-b)T,\ s=bT$。则 $(\gamma^k-1)/(4t)=1/(4s)$。用 (2) 的正次式
$$
           e^{-h/(4s)}v_t=\frac{n(t)}{n(bt)}v_{bt}
$$
与 $v_s$ 在阈值 $h\le L$ 上乘正的逆指数配对，再去 $L$，由 (3) 得
$$
        n(T)=\frac{n((1-b)T)n(bT)}{n((1-b)bT)} .
$$
这一步在右边使用 $K(bt,s;0)$ 及实结构，指数落在第二个热参数 $s$ 上。

设 $N(x)=\log n(e^x)$。则
$$
       N(x)-N(x+\log(1-b))
             =N(x+\log b)-N(x+\log b+\log(1-b)).
$$
$N''$ 一致有界，由同一热波滑动幂和两阶导数界。除以 $-\log(1-b)$，得 $N'(x)-N'(x-k\log\gamma)=O(\gamma^{-k})$。将 $x$ 和 $x-\log\gamma$ 分别代入，共同的尾列极限给 $N'(x)=N'(x-\log\gamma)$。因此 $C(t)$ 是常数。按[互逆截锥 (2)–(5)](reciprocal.md#离散缩放)即得整场固定。这里先得到离散缩放，再用该稿的标量内点唯一性与对数凸性消去周期。

## 应用于实盘的角带

沿用[内外角频 (1)–(3)](circle.md)。对固定 $0<q<1$，定义
$$
     \mathfrak a_X(u,q)=
                1-\frac{C_u(q,q)^2}{A_u(q,q)B_u(q,q)} .
$$
两侧范数在 $u>0$ 都严格正，且此函数实解析。由[角带上的互逆截锥](circle.md#角带上的互逆截锥)，其零点恰为 (1) 中 $t=(q^{-1}-1)/(4u),\ \gamma=1/q$ 时的共线。因此在每一枚非固定切线上 $\mathfrak a_X(u,q)>0$ 于除离散集以外的全部 $u>0$。

具体对 $I=[a,b]\Subset(0,\infty)$，$a<b$，
$$
 \begin{aligned}
     &\inf_{f\in C(I)}\lim_{R\to\infty}\frac1{R^2}
         \sum_{m/R^2\in I}
              \|B_{m,R}(q)-f(m/R^2)A_{m,R}(q)\|^2\\
     &\qquad=\int_I B_u(q,q)\mathfrak a_X(u,q)\,du .
 \end{aligned}                                                       \tag{4}
$$
由角带极限对每个固定 $f$ 取极限，然后取连续函数 $f(u)=C_u(q,q)/A_u(q,q)$ 即达最小值。若 $f$ 随 $R$ 变化，但族一致有界且等度连续，任何相应下极限仍至少为右边，取一致收敛子列即可。固定时右边为零。不能仅从这个弱收敛把最小化提前到每个整数 $m$ 独立进行。[逐阶夹角](alignment.md)另用实偏心点的每阶上盖处理这种提前优化。
