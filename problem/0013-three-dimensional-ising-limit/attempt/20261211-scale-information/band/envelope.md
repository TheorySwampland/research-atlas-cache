# 从两份临界二次上盖到相对形状的对数损失

ising-04，Lacia。采用 [单层频率代价 (1)–(7)](penalty.md)、[均场最大点 (4)](scalar.md)、[体积与换元 (1)–(3)](shape.md) 的题定模型、单位及候选输入。以下比较原格产生的任意两枚实际磁切线 $X,Y$，单位固定，不要求尺度律。$A,B$ 为实可逆坐标矩阵，$a,b$ 分别为行列式绝对值，正剂量 $t$。记 $s_1\ge s_2\ge s_3>0$ 为 $(a/b)^{1/3}BA^{-1}$ 的奇异值。交换两层后可只考虑
$$
                s_1=R,\qquad s_2=T,\qquad s_3=1/(RT),
                             \qquad R\ge T\ge1 .
$$
上次 [均场终值 (1)](crossed.md) 给严格幂。以下取任意 $3/2<\tau<3-2\beta$，有
$$
       \boxed{\qquad
         0<\Pi(A,B;t)-M_{XY}(a,b;t)
               \le \frac{C(\log(2+R))^d}{R\,T^{\tau-1}} .
          \qquad}                                                   \tag{1}
$$
常数和对数次数有限，可依两场及 $a,b,t,\tau$，不依 $R,T$。当 $T=1$ 时，[联合高斯符号 (1)](copula.md) 给 $c/R$ 的下盖。此处的多项对数来自单层的高频截断。

## 两个场单位

按 [固定形状换元 (2)](shape.md#固定盒与换元) 先取 $A=I$、$B=\lambda\operatorname{diag}(R,T,1/(RT))$，$\lambda^3=b/a$，将剂量换成 $t/a$，压强最后乘 $a$ 即可。为标清两份体积，下面的算子式仍以一般正对角 $A,B$、一般 $t$ 写出，最后估计积分才用这一规范。

给均场目标
$$
              t mn-aI_X(m)-bI_Y(n)
$$
取任一正的最大点。写
$$
    h_X=t n/a,\qquad h_Y=t m/b,\qquad
    c_X=h_X/m,\qquad c_Y=h_Y/n,\qquad
             K_Z=F_Z(h_Z)-h_Z^2/(2c_Z).
$$
则
$$
          \boxed{\qquad
             ab\,c_X c_Y=t^2,\qquad
                   aK_X+bK_Y=M_{XY}(a,b;t).
                  \qquad}                                          \tag{2}
$$
第一式给随后的临界算子范数，第二式支付全部主项。若把原先验场换成 $u X$，只须把单层压强换成 $F_X(u h)$，共轭为 $I_X(m/u)$，故同时换两场幅度时等于把辅助剂量乘两幅度之积。此处未把坐标的体积因子混作磁幅度。

## 固定域上的两次积分

取大物理立方 $D$，使用两份 [确定乘子 (7)](penalty.md#单层二次上盖)，共同截止半径 $L\ge1$，各取自己的 $h_Z,c_Z$ 和相应常数。物理坐标的正算子 $C_1,C_2$ 的乘子为
$$
          k_1(q)=a^{-1}G_{X,L}(A^{-\top}q),\qquad
          k_2(q)=b^{-1}G_{Y,L}(B^{-\top}q).
$$
应用上盖时在 $AD,BD$ 各自原生长方体外扩固定宽度二，因而对物理支撑为 $D$ 的任意实二次窗 $f$，
$$
      E e^{X_A(f)}
         \le \exp\left(B_1+\tfrac12\langle f,C_1 f\rangle\right),
      \qquad
      B_1=a(K_X+C e^{-b_0 L^\eta})|D|+O_{A}(|\partial D|).
$$
第二层同样，常数记为 $B_2$，$b_0,\eta$ 可取两层共同正下盖。上述面积常数可依赖固定形状，先取无限体积极限。$k_i$ 有界、二次可积，且 $t^2\|C_1\|\|C_2\|=1$，这里用 (2)。

记 $P_D$ 为物理域 $D$ 的乘法投影，$C_{i,D}=P_D C_i P_D$。对 $0<r<1$ 有
$$
 \begin{aligned}
   \log E\exp\left(rt\int_D X_A Y_B\right)
     \le B_1+B_2+\frac12\sum_{j\ge1}
        \frac{(rt)^{2j}}j\operatorname{Tr}[(C_{1,D}C_{2,D})^j].
 \end{aligned}                                                       \tag{3}
$$
先以有限分片在 $D$ 内同时投影两场。给定第二层，把第一层按上盖积分，剩下指数二次项可写为一个中心高斯向量的线性指数平均，协方差是 $(rt)^2 C_{1,D}$ 的相应有限维压缩。再按第二层上盖积分，并用有限维高斯行列式公式。矩阵乘积的幂迹也可用中间夹有平方根的非负算子读取。分片趋细时左侧按 [双层积分](../relative/continuity.md#有界域和自由耗尽) 收敛。两份压缩都在 Hilbert–Schmidt 范数收敛，因乘子二次可积。右边级数有由 $r^2<1$、两算子范数及两 Hilbert–Schmidt 范数给出的几何和上盖。故得 (3)。

## 每体积迹

对任意固定 $j\ge1$，
$$
      \lim_{D\uparrow\mathbb R^3}|D|^{-1}
              \operatorname{Tr}[(C_{1,D}C_{2,D})^j]
                           =\int (k_1 k_2)^j\,dq_* .
$$
具体地，将两端 $P_D$ 之间所有中间投影依次换成恒等。乘子为有限个 $k_i$ 乘积的算子 $C$ 有平方可积卷积核 $K_C$，所以
$$
   |D|^{-1}\|(1-P_D) C P_D\|_{\rm HS}^2
       =\int |K_C(z)|^2\frac{|D\setminus(D-z)|}{|D|}\,dz=o(1).
$$
每一步误差在缺口一侧有这一跨壁因子，另一侧的有界乘积只需保留一枚 $O(\sqrt{|D|})$ 的 Hilbert–Schmidt 因子。全去掉后把乘子幂分为两份二次可积的乘子作迹配对即得。两原算子的平方范数除以体积一致有界，故 (3) 可逐项过极限。先固定 $r<1$，再由压强连续与单调收敛令 $r\uparrow1$。得到
$$
   \boxed{\quad
        \Pi(A,B;t)-M_{XY}(a,b;t)
           \le C e^{-b_0 L^\eta}+
                  \frac12\int -\log(1-t^2 k_1(q) k_2(q))\,dq_* .
          \quad}                                                    \tag{4}
$$
此式右端没有乘体积分母的损失。临界范数一只在过体积极限后使用。

## 交叉方向

现在用首节的 $A=I$ 规范。将 $q=(x,y,z/(RT))$，第二层读取 $\lambda^{-1}(x/R,y/T,z)$。写 $k=t^2 k_1 k_2$，由 (2) 及各乘子定义，在这组变量中
$$
  \begin{aligned}
    &1-k\ge c'\min(1,x^2+y^2+z^2),\\
    &0\le k\le
     \frac{C L^{2\tau}}
       {(1+|(x,y)|^\tau)(1+|(y/T,z)|^\tau)} .
  \end{aligned}
$$
单位球内对数可积，外面 $-\log(1-k)\le Ck$。在 $x,z$ 上分别积分，右边得到
$$
       C L^{2\tau}(1+|y|)^{1-\tau}(1+|y|/T)^{1-\tau}.
$$
在 $y$ 上分 $|y|\le T$ 与其余范围，积分至多 $C L^{2\tau}T^{2-\tau}$，用到 $3/2<\tau<2$。乘上 Jacobian $1/(RT)$。取 $L$ 为足够大常数乘 $(\log(2+R))^{1/\eta}$，即得 (1)，严格下盖见 [有限增益](gain.md)。

**未决。** 此处没有估出对数是否必要。上盖只支付了相对形状的两个方向。纯相似缩放对应 $R=T=1$，本页没有给该分支的跨单位符号。
