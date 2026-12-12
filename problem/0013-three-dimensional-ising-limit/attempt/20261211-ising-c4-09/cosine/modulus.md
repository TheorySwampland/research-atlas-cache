# 任意实背景的严格模比较与二点下盖

使用 [差窗稿](difference.md) 和 [双条带稿](strip.md)，记号沿后者；任意有限零场铁磁图和任意实际磁切线均适用。$h$ 是实背景，$c=\Gamma_h(0,0)$，$a_*=1/F(x),b_*=1/F(y)$。写
$$
       T_\pm(s,t)=|Z(h+\mathrm i(sx\pm ty))|,\qquad
       D(s,t)=\frac{T_-(s,t)-T_+(s,t)}{T_-(s,t)+T_+(s,t)}.
$$
对 $0<s<a_*,\ 0<t<b_*$，有

$$
     \boxed{\quad
       D(s,t)\ge \frac1{16}(1-s/a_*)(1-t/b_*)\,
                         \tanh\left(\frac{st\,c}{4\pi^2}\right).\quad}    \tag{1}
$$

特别在实际切线上 $T_->T_+$，这里不要求 $h$ 同号。确实对实场 $h$，删根式给 $c\ge E[X(x)X(y)]/Z(h)^2$。有限图上 [删根表示 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md) 中余图实配分至少为一，由对称性即得；沿格极限用指数矩传递。实际磁切线非零正窗之间二点严格正。有限图若两窗之间至少有一对同连通分量的正权站，亦得严格性。

## 小矩形

若 $F(ax+by)<1$，在 $0<s<a,\ 0<t<b$ 有
$$
 2st c\, l(s/a)l(t/b)
     \le \log\frac{T_-}{T_+}
     \le 2st c\, u(s/a)u(t/b),\quad
 l(z)=\frac{\sin(\pi z)}{\pi z},\quad
 u(z)=\frac{\tan(\pi z/2)}{\pi z/2}.                                \tag{2}
$$
由[双条带 Poisson 表示](strip.md)，只需逐核比较
$$
  \frac{P_a(s,d)}{s k_a(d)/a}
      = l(s/a)\frac{\cosh(\pi d/a)+1}{\cosh(\pi d/a)+\cos(\pi s/a)} .
$$
该式在 $l(s/a)$ 和 $u(s/a)$ 之间。取 $a=a_*/2,b=b_*/2$ 时由[正窗首根凸性](../angle.md)有 $F(ax+by)\le1$，先缩小两宽再趋近即可得到同一界。于 $(s/4,t/4)$，两份 $l$ 各至少为 $2/\pi$。所以
$$
          D(s/4,t/4)\ge\tanh(st c/(4\pi^2)).
$$

## 传向较大的矩形

固定实 $t$，函数
$$
     z\longmapsto
         \frac{Z(h+\mathrm i(zx+ty))}{Z(h+\mathrm i(zx-ty))}
$$
在 $0<\Re z<a_*$ 解析且模不超过一，因虚参数的虚部只改实背景。固定实 $s$ 时将 $x,y$ 互换得到另一条带的同一模比，实参数处分母只作复共轭。对任一这样的函数 $f$，$d_f=(1-|f|)/(1+|f|)$ 满足
$$
 d_f(s)\ge d_f(s/4)\frac{\tan(\pi s/(8a_*))}{\tan(\pi s/(2a_*))}
            \ge d_f(s/4)\frac{1-s/a_*}4 .
$$
第一步把条带用 $\exp(\mathrm i\pi z/a_*)$ 映到上半平面，用 Schwarz–Pick。两实点映到单位半圆上，双曲距离为两正切之比的对数，圆盘中心到像点的距离为 $-\log d_f$。恒模一时直接成立。第二步用 $\tan(v/4)\ge v/4$、$\sin v\le v$、$\cos v\ge1-2v/\pi$，$v=\pi s/(2a_*)$。先推 $s$ 再推 $t$，即得 (1)。

这里的显式下界在任一端点趋零。零实背景的端点严格性需用[严格差窗稿](strict.md)的不同论证。
