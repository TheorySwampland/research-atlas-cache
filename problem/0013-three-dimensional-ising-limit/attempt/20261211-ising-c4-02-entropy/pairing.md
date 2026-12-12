# 二动量的有号配对

ising-c4-02，Lacia。沿用 [高横动量 (1)–(3)](high.md) 的全部输入。另用 [有理接触和式 (1)](sum.md)，其中 $u=0$ 由 [07 完整向量 (1)](../20261211-ising-c4-07-radial-comparison/global/vector.md) 给出。

## 结论

对所有实 $q,r\ne0$，令 $a=\max(|q|,|r|),\ b=\min(|q|,|r|)$，$D$ 为无迹应力质量常数。则
$$
 \boxed{\qquad
  \langle Z_q,\nu(q-r) Z_r\rangle
        =\frac{\pi D}{4}\frac{b(a-b)^2}{a(a+b)}
                    \,\mathbf1_{\{qr>0\}},\qquad c=\frac{3D}4 .
 \qquad}                                                           \tag{1}
$$
这里 $\nu(p)=1-\int e^{ipx}\mu(dx)$，$c$ 为高横动量稿 (2)–(3) 的常数。输入是完整内部空间的等式，输出只涉及应力三个标签的压缩。08 的[三点核检验](../20261211-ising-c4-08-even-spectrum/pair.md)表明 (1) 也与其三点实现的应力压缩相容。不能单由本式判断全自旋等式是否成立。

## 取去掉二阶的平面波

以高横动量稿 (1) 记 $A_q$。取光滑实截断 $\chi$，一附近及其内部取一，区间 $[-2,2]$ 外取零。对
$$
       g_q(x)=e^{iqx}-1-iqx+q^2x^2/2
$$
使用 $g_q(x)\chi(x/R)(1-\chi(x/\delta))$。在 $R\to\infty,\ \delta\to0$ 时，其导数在 $L^2(dx/|x|^4)$ 趋于 $g_q'$，由原点三阶消失和无穷至多二次增长。高横动量稿 (2) 左端的向量趋于 $A_q$。确实 $e^{iqx}\chi(x/R)$ 用近似单位和该稿 $\|A_p\|\le C|p|^{5/2}$。其余 $x^j\chi(x/R)$ 项的读取范数为 $O(R^{j-5/2})$，$0\le j\le2$。原点去掉的 $g_q(x)\chi(x/\delta)$ 按 $x=\delta s$ 有尺度一的任意固定阶半范数 $O_q(\delta^3)$，故读取范数为 $O_q(\sqrt\delta)$。极化得
$$
       \langle A_q,A_r\rangle
          =\frac{\pi c}6 qr \big(
            |q-r|^3-|q|^3-|r|^3+3qr(|q|+|r|)\big).                  \tag{2}
$$
所用积分是
$$
    \int_{\mathbb R}\frac{\cos(tx)-1+t^2x^2/2}{x^4}\,dx
                         =\frac{\pi}6|t|^3 .
$$
二次求导用 $\int(1-\cos tx)/x^2\,dx=\pi |t|$ 即得。把 $g'_q=iq(e^{iqx}-1-iqx)$ 乘开，常数和二次项合在一起使用该积分与其一次导数，奇部为零。

## 两个长度端点

在正长度紧带上先按普通内积展开 (1) 的膨胀向量，去带后有
$$
 \begin{split}
   \frac{\langle A_q,A_r\rangle}{q^2r^2}
        =\langle v_q,v_r\rangle-\langle Z_q,\nu(q-r)Z_r\rangle
          +\langle Z_q,\nu(q)Z\rangle+\langle Z,\nu(-r)Z_r\rangle .
 \end{split}
$$
这里 $v_q$ 也可以保留零长度部分。事实上 $\mu(\{0\})v_q=0$ 由 07 完整向量稿给出，而 $\mu(\{0\})$ 在零长度上为一。其他项均先合并为 $\nu$ 再去带，故由二阶上盖及长度尾收敛。两项端点由 [和式 (1)](sum.md)、实结构、反射及伸缩等于零。直接在质量变量积分给
$$
            \langle v_q,v_r\rangle
                   =\pi D\frac{|qr|}{|q|+|r|}
                                 \mathbf1_{\{qr>0\}} .
$$
令 $q=r=1$ 得 $\pi D/2=2\pi c/3$，故 $c=3D/4$。再按两动量的符号展开 (2) 即得 (1)。

**核验范围。** 从等距式到核公式的常数已逐项自查。等距式和完整两光线输入均待独立复核。
