# 四个动量的带号自旋与无权差

本稿沿用 [08 四参数式](../../20261211-ising-c4-08-even-spectrum/four.md) 的参数次序，输入另有[混合对易子传递 (1)](../wave/transfer.md)、[静止自旋正则性](../wave/regular.md)和[两位置配对导数](../wave/first.md)。均为伸缩不变概率上的候选输入。[全向量式](../global/vector.md) 的换轴反射为 $\mathscr R(v)$，真实应力项为 $\mathcal E$，物理角动量为[自旋稿](spin.md)的 $J$。只给必要方程。

## 记号

设 $x=(p,q;r,s)$，$v=p+r=q+s$，$t=p-q=s-r$，$pqrs\ne0$。用
$$
 \begin{aligned}
   X(r,p)&=\nu(r)Z_p/r^2,\qquad K(p,q,h)=\langle Z_p,\nu(h)Z_q\rangle,\\
   D_x&=K(p,q,-r)+K(p,q,s)-K(p,q,t),\\
   C_x&=\langle X(r,p),X(s,q)\rangle,\qquad
   J_x=-i\langle X(r,p),J X(s,q)\rangle .
 \end{aligned}
$$
本页的 $C_x$ 表无权 Gram 配对，与 08 稿中用于加权差的 $C$ 不同。$K,C_x,J_x$ 为实，因楔反酉与横向反射合成后保持 $X$，把 $J$ 送至 $-J$。用三个操作
$$
 T x=(p,q;-s,-r),\qquad Ux=(r,s;p,q),\qquad Vx=(q,p;s,r).
$$
特别 $C_{Tx}=C_x$，由 $\nu(-r),\nu(s)$ 交换得到；$C_{Vx}=C_x$，$J_{Vx}=-J_x$。

## 两份已知校正

定义 $F(a)=K(p,a,-r)$，以下撇号只微分第二个插槽。设
$$
 \begin{aligned}
 P_x&=\frac1{r^2}
     \left(\frac{F(v)-F(-s)}{(v+s)^2}
                 -\frac{F(v)-F(q)}{s^2}
                    +\frac{v F'(v)}{s(v+s)}\right),\\
 L_x&=\frac{F(-s)-F(q)}{r^2},\quad
 c_x=P_x-P_{VUx},\qquad
 d_x=L_x-L_{VUx},\qquad j_x=\frac{d_x-d_{Vx}}{2v}.
 \end{aligned}                                                       \tag{1}
$$
先假定所用分母都非零。$F(v)$ 为匹配传递，可用 [02 双动量式](../../20261211-ising-c4-02-entropy/pairing.md)，而
$$
 F'(v)=\left.\partial_a K(p,a,p-a)\right|_{a=v}
                +\left.\partial_h K(p,v,h)\right|_{h=p-v}
$$
的末项由 [wave 一阶式](../wave/first.md) 给出。$F(a)$ 在 $a$ 离零时可微，由 [02 长度式 (3)](../../20261211-ising-c4-02-entropy/contact.md) 在 $\Lambda$ 权下的参数微分可见。

有两个差公式
$$
                C_x-C_{Ux}=c_x,\qquad
                   J_x+J_{Ux}=j_x .                                 \tag{2}
$$
为证，先按真实应力的正、负两行作部分分式。由 $[v_a]_+=D a/(a+iM)$，
$$
 \begin{aligned}
  \mathcal E(s,q)
     &=\frac{v_{-s}-v_v}{(v+s)^2}
          -\frac{v_q-v_v}{s^2}-\frac{v v'_v}{s(v+s)},\\
   (M^2-v^2-i v J)\mathcal E(s,q)&=v_q-v_{-s}.
 \end{aligned}                                                       \tag{3}
$$
第二式中正行的乘子正好为 $-(v+iM)^2$，负行为共轭。两条式子都在真实应力子空间中，右侧是 Hilbert 向量。与 $X(r,p)$ 配对分别得 $P_x,L_x$，因 $v_a=Z-Z_a$，且第一式的常数项相消。换轴关系为
$$
 X(r,p)=\mathscr R(v)X(p,r)+\mathcal E(r,p),\qquad
           \mathcal E(r,p)=-\mathscr R(v)\mathcal E(p,r).
$$
故无权内积之差为
$\langle X(r,p),\mathcal E(s,q)\rangle-\langle\mathcal E(p,r),X(q,s)\rangle=c_x$。
令 $A_x=\langle M X(r,p),M X(s,q)\rangle$。按同法在两槽之间放入 $M^2-v^2-i v J$，换轴后 $J$ 变号。将第二个校正转至第一槽时再取伴随，故两处校正用的都是 (3) 第二式。于是
$$
             A_x-A_{Ux}-v^2 c_x+v(J_x+J_{Ux})=d_x .
$$
将 $x$ 换为 $Vx$ 后相减即得 (2)。这里双槽先在 $M$ 型域和 $J$ 半阶域计算。全部 $X$ 在这两个域中，$\mathcal E$ 在 $M^2,J$ 的算子域，可将校正移槽。

## 消去双读数

以 $K_3'$ 表第三变量的偏导数。定义
$$
             d_x^0=\frac{K_3'(p,q,t)}{rs}
                        -\frac{t D_x}{r^2s^2} .
$$
除了 08 的质量配对约束外，还有以下只涉及单个位置配对的必要方程，
$$
 \boxed{\quad
       c_x=c_{Tx}=c_{Vx},\qquad
       d_x^0+d_{Ux}^0-t c_x=j_x+j_{Tx} .
       \quad}                                                       \tag{4}
$$

证明。用[混合对易子传递](../wave/transfer.md)，将两剖面复线性延拓成 $1-e^{-irz},1-e^{isz}$。对固定不为零的 $p,q$，先乘紧截断，后用[自旋图 (1)](../wave/regular.md)对 Fourier 近似单位取图极限。右侧乘子首项的 $z$ 由 $\|\Lambda Z_p\|,\|\Lambda Z_q\|$ 和大长度二次范数支付，小长度扣去一次项后用二阶矩。导数打在截断上的项同样受控且逐点趋零。

未除 $r^2s^2$ 时，$m(zf'g')$ 的配对为 $i r s K_3'(p,q,t)$。两个协方差的负和为
$-i t(D_x-r^2s^2 C_x)$。由 $J J_t=-2i M J_w$，未经剖面读取的两端旋转项依 [wave 传递 (1)](../wave/transfer.md) 给 $-2 i t r^2s^2 C_x$。整理得
$$
                   J_x+J_{Tx}=d_x^0-t C_x .                         \tag{5}
$$
$U$ 将 $t$ 换成 $-t$。同时把两端交换并反转所有参数，不改变 $J$ 配对，因为纯横反射与交换各变一次号。因而 $J_{TUx}=J_{UTx}$，$C$ 同理。合并 (2) 和 (5) 即证 (4)。

**范围。** 对零分母情形可以保留未分解的 (3) 或取连续极限。特别 $v=0$ 时 $\mathcal E=0$，$j_x$ 可直接取零。上式没有决定 $K$ 在全部不匹配传递处的值，也没有单独排除非零泄漏。
