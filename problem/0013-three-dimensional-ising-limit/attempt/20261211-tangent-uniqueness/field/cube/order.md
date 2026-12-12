# 任意固定奇阶在每个正剂量的双侧比较

采用[端点低频 (1)–(3)](band.md)、[强源磁荷 (1)](deep.md)、10 端[指数混合尾 (1)–(5)](../../../20261211-ising-c4-10-replica-coupling/tilt/tail.md)、[高阶上盖 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/hierarchy.md)和[双曲线 (1)](../wedge/hyperbola.md)等候选输入。固定任一切线和任一正单位，$f$ 是非负光滑紧支面密度，$q$ 为远端磁荷。$T_n$、$H_{2n+1}$、$B_n$ 见[端点稿](band.md)，$B_n=\partial_s|_0 T_n(f_s)$ 为保质量放大的导数。

## 结论

对所有整数 $n\ge1$，有与窗、场单位、切线、阶数无关的 $C\ge1$，
$$
   \boxed{\qquad
       \frac{H_{2n+1}(f)}{C^n(n-1)!}
             \le B_n(f)
             \le C n^{26}\log^5(2+n)\,H_{2n+1}(f).
        \qquad}                                                     \tag{1}
$$
上盖已有 10 端证明，本页只给下盖。在 $n=1$ 时可直接用[逐剂量实轴稿](cover.md)。下盖常数随阶数变差，不能直接换成逐个指数混合分位的速度结论。

## 由首根及尾单调性控制矩

记
$$
  \begin{aligned}
     q(\sqrt v f)/\sqrt v&=\int(1+v x)^{-1}\,d\rho_f(x),\\
     D_f(t)&=\int e^{-t/x}\,d\rho_f(x),\\
     a_n(f)&=\int x^n\,d\rho_f(x)
            =\frac1{(n-1)!}\int_0^\infty t^{n-1}D_f(t)\,dt .
  \end{aligned}
$$
由[尾稿 (2)、(5)](../../../20261211-ising-c4-10-replica-coupling/tilt/tail.md)，$h\le f$ 时 $0\le D_f-D_h\le|f-h|$，且 $\rho_h$ 的支撑上盖为
$C_0\sup_{0\le k\le h,|k|>0}E_3(k)/|k|$。因此
$$
         \boxed{\qquad a_n(f)\le C^n\int f V_f^n.\qquad}            \tag{2}
$$
这一步也适用于非负有界紧支体密度。具体地，固定 $t>0$，令 $h=f\mathbf1_{\{V_f\le t/(L n)\}}$。对其任一子窗 $k$ 有 $V_k\le V_f$，所以 $\rho_h$ 支在 $[0,C_0 t/(L n)]$，并有
$$
        D_f(t)\le\int_{\{V_f>t/(Ln)\}} f
                   +e^{-L n/(2 C_0)}D_f(t/2).
$$
乘 $t^{n-1}/(n-1)!$ 积分。第二项是 $2^n e^{-L n/(2 C_0)}a_n(f)$，$L$ 足够大固定可吸收。第一项的系数为 $(L n)^n/n!\le(eL)^n$，得 (2)。

## 在弱部增添强部

按[端点稿](band.md)取 $h=f\mathbf1_{\{U_f<\delta\}}$，$b=f-h$，$M_n=\int h V_h^n$。由[逐阶公式 (3)](../wedge/hierarchy.md#实轴上消去前几项)和 (2)，
$$
                 H_{2n+1}(h)
            =2n\int\frac{x^n}{(1+x)^{n+1}}\,d\rho_h(x)
                            \le C^n M_n.
$$
对全纯差 $R(v)=[q(\sqrt v f)-q(\sqrt v h)]/\sqrt v$，在 $|v-1|\le1/2$ 由双曲线实轴比较沿 $h+t b$ 积分，得
$$
       |R(v)|\le\int_0^1 Dq(\sqrt{\Re v}\,(h+tb))[b]\,dt
                   \le q(\sqrt{\Re v}\,b)/\sqrt{\Re v}\le C q(b).
$$
确实 $\sqrt v$ 取实部正的分支时，双曲线参考剂量为 $\sqrt{\Re v}$。末两步用 GHS 和正射线凹性。故 Cauchy 给
$$
    |H_{2n+1}(f)-H_{2n+1}(h)|
                =2n\,|R^{(n)}(1)|/n!\le C^n q(b).
$$
于是在任意剂量下
$$
                H_{2n+1}(f)\le C^n[M_n+q(b)].
$$
代入[弱部 (3)](band.md#任意固定阶)及[强部 (1)](deep.md)给出 (1)。

特别在零剂量首项上有
$$
 \frac{2n}{C^n(n-1)!}\, a_n(f)
       \le -\partial_s|_0 a_n(f_s)
       \le 2 C n^{27}\log^5(2+n)\,a_n(f).
$$
这里 $T_n(tf)=t|f|-t^{2n+1}a_n(f)+O_f(t^{2n+3})$，$s$ 的一次微分按固定阶指数矩传递。逐个 $n$ 的正下盖已有[前缀稿 (2)](order-loss.md)，本页新增逐剂量结论及常数控制。
