# 同一总动量下的位置协方差反演

本端 ising-c4-07。采用[振荡波压缩 (1)](../global/projection.md)、[完整换轴式 (1)–(2)](../global/vector.md)、[02 和式 (1)–(2)](../../20261211-ising-c4-02-entropy/sum.md) 的候选输入。沿用伸缩不变概率，取 $A=\pi D/4$。本页给[四参数无权差](four.md)的简化版。下述直接证明无须先用三参数置换余项。

## 两张互补投影

取内部位置的测度膨胀 $\iota:\mathcal K\to\mathcal P$，$X$ 为真实位置乘法，$m(f)=\iota^* f(X)\iota$，$\Pi=\iota\iota^*$ 为常截面投影。注意它与[振荡波稿](../global/projection.md)的 $P$ 不同。记
$$
 w_p=e^{-ipX}\iota Z_p-\iota Z,\qquad w_0=0,\qquad
 k(p,q)=A\,\frac{\min(|p|,|q|)^2}{\max(|p|,|q|)}
                                   \mathbf1_{pq>0}.
$$
任一变量为零时 $k=0$。$w_p$ 的收敛按上述振荡波稿。对每个实 $v\ne0$，令 $r=v-p$，写
$$
         U_v(p)=\frac{p}{r} e^{ivX}(w_p-w_v),\qquad
          u_v(p)=\iota^* U_v(p),\qquad Y_v(p)=(1-\Pi) U_v(p).
$$
在 $p=v$ 以连续延拓定义。这里 $U_v$ 是一族向量。若 $pr\ne0$，有
$$
 \begin{aligned}
       u_v(p)&=\frac{p}{r}\big(v_v-v_p-\nu(r)Z_p\big),\\
       Y_v(p)&=\frac{p}{r}(1-\Pi)(e^{irX}-1)\iota Z_p ,
 \end{aligned}                                                       \tag{1}
$$
其中 $v_p=Z-Z_p$ 在正长度带上读为 [02 的有理质量波](../../20261211-ising-c4-02-entropy/contact.md)。差的解释不遗漏零长度分量，因为 $\mu(\{0\})$ 消灭 $v_p$。由 $\|X\iota Z_p\|^2=A/|p|$、$\Lambda Z_p$ 的连续性及 $v_p$ 可微，
$$
       U_v(0)=0,\qquad
               U_v(v)=v\iota v'_v+i v X\iota Z_v .
$$
两项正交，因 $\iota^*X\iota=0$。

## 反演

对所有实 $p,q$，$r=v-p,s=v-q$，有
$$
 \boxed{\begin{aligned}
            u_v(p)&=\mathscr R(v)u_v(r)+v v'_v,\\
   \langle Y_v(p),Y_v(q)\rangle-k(p,q)
          &=\langle Y_v(r),Y_v(s)\rangle-k(r,s) .
 \end{aligned}}                                                      \tag{2}
$$
第二式的内积是 $(pq/(rs))\langle Z_p,(m(e^{i(s-r)x})-
 m(e^{-irx})m(e^{isx}))Z_q\rangle$。因此其两槽的同一份条件位置律是必需的。

**第一式。** 在 (1) 作差，真实剪切之外的项由[向量式](../global/vector.md)相消，剩
$$
     \frac p r(v_v-v_p)-\frac r p\mathscr R(v)(v_v-v_r)
                             -pr\,\mathcal E(r,p) .
$$
正行除以 $D$ 后用 $z=iM$、$[v_t]_+/D=t/(t+z)$ 代入，展开是
$$
  \frac p r\left(\frac v{v+z}-\frac p{p+z}\right)
   -\frac r p\left(\frac{v-z}{v+z}\right)^2
          \left(\frac v{v-z}-\frac r{r-z}\right)
        -\frac{prvz}{(v+z)^2(r-z)(p+z)}
    =\frac{vz}{(v+z)^2}.
$$
负行换 $z$ 的号，故得第一式。特别有 $\mathscr R(v)u_v(v)=-u_v(v)$。

**第二式。** 由 [wave 一阶式](../wave/first.md)及质心零，
$$
     \langle Y_v(v),Y_v(p)\rangle=k(v,p),\qquad
                         \|Y_v(v)\|^2=k(v,v).
$$
于是用 $w$ 的已知 Gram 核
$$
      h(p,q)=A\big(3\min(|p|,|q|)-
                     \min(|p|,|q|)^2/\max(|p|,|q|)\big)
                                           \mathbf1_{pq>0}
$$
可求出
$$
 \begin{aligned}
   H_v(p,q)&=\langle U_v(p),U_v(q)\rangle
       =\frac{pq}{rs}\big(h(p,q)-h(v,q)-h(p,v)+h(v,v)\big),\\
   c_v(p)&=\langle u_v(p),u_v(v)\rangle
     =-\frac{pv}{r}\big(\partial_2 h(p,v)-\partial_2 h(v,v)\big)
                                                  - k(v,p).
 \end{aligned}
$$
最后一个 $\partial_2 h(v,v)$ 只微分第二槽，等于 $A\operatorname{sgn}v$。由 (2) 首行，
$$
   \langle u_v(p),u_v(q)\rangle-
    \langle u_v(r),u_v(s)\rangle=c_v(p)+c_v(q)-A|v|.
$$
直接代入上列分段式得
$$
             H_v(p,q)-H_v(r,s)
               =k(p,q)-k(r,s)+c_v(p)+c_v(q)-A|v| .                 \tag{3}
$$
例如 $0<p<q<v$ 时，
$H_v(p,q)=A p[q(2v-q)-p^2]/(v(v-p))$，$c_v(p)=A p$。一般可在 $0,p,q,v$ 的 24 个严格次序逐一去掉绝对值检验，核对见[有理检查](reciprocity.py)。连续性给端点。两投影相减即为 (2)。

## 差值的负定函数

在交换表示中，按 $Z_1$ 平方权取每份位置概率的两个条件独立读数 $x,x'$。令
$$
   \phi(t)=\langle Z_1,(1-m(e^{itx})^*m(e^{itx})) Z_1\rangle
          =\int(1-\cos(t(x-x')))\,d\beta.
$$
这里 $\beta$ 是上述两次读数的测度。它可以有无限总质量，但 $\int(x-x')^2d\beta=2A$。因此 $\phi$ 是偶的条件负定函数。在 (2) 取 $p=q=1,v=1+t$，对交换后的两项用伸缩 $Z_t=\sqrt t\,U_{1/t} Z_1$，此处的 $U$ 是[内部伸缩](../wave/regular.md#缩放及剖面)。得到
$$
         \boxed{\quad \phi(t)=A(t^2-t^3)+t^5\phi(1/t),\qquad t>0 .\quad} \tag{4}
$$
特别 $R(t)=A t^2-\phi(t)\ge0$ 满足 $R(t)=t^5R(1/t)$。对 $0<p<v$，由 $c_v(p)=A p$ 和 Cauchy，
$$
  \|Y_v(p)\|^2\le H_v(p,p)-A p^2/v=A p^2/v .
$$
所以 $0\le\phi(t)\le At^2/(1+t)$。由 $\phi(t)=O(t)$ 于无穷端，$R(t)=O(t^3)$ 于零端。对 $2<\Re s<3$，有绝对收敛的 Mellin 恒等式
$$
     I(s)\int |x-x'|^s d\beta
                    =I(5-s)\int|x-x'|^{5-s}d\beta,\qquad
 I(s)=\int_0^\infty\frac{u^2/2-1+\cos u}{u^{1+s}}du .              \tag{5}
$$
确实对实 $s$ 先由非负性换序，再对复参数用实部的可积上盖。$R$ 本身的 Mellin 对称就是 (4) 的换元。这里保留的是条件差值的分数阶矩，未从 (4)–(5) 得到 $B=0$。
