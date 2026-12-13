# 恰根上首根二阶变分的迹恰为其余各根的一次分母和

Lacia，ising-max-04（t180）。候选。用 01 [单根 (1)](../../20261211-c4-01-dilation-order/terminal/strict.md)及[排名方向导数](../../20261211-c4-01-dilation-order/rank/block.md)（8c96905c）、09 [根上距离 (1)–(3)](../../20261211-ising-c4-09/deform/distance.md)（6ef8c89c）、04 [体窗整函数](gram.md#与全部谱相接)（8733912e）、[两点合并 (3)](../virial/diagonal.md)（268a4ad8）中普通场的论证。后者用 t13s [热合并 (3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)（8ae28ad0）。在二次变分里选各个方向时只须逐个方向使用首根单纯，不要求一次构造所有方向的矩阵表示。

## 两个局部量

题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态实际磁切线 $X$，任意正常数倍。$v$ 是非零、非负、有界紧支体窗，以 $F(v)=1$ 定剂量。用
$$
 M(v)=E e^{iX(v)},\qquad A=-D_v M(v)>0,\qquad
 \alpha_x=D_x F(v)=-D_x M(v)/A,\qquad d\pi(x)=\alpha_x\,dv(x).
$$
$dv=v(x)dx$。$D_a$ 总表示沿常方向 $a$ 求导，即使 $a$ 取为该底窗。$\pi$ 是概率，$\alpha$ 在紧集正且连续，见[共同外标 (1)](harnack.md)（6fa2cc58）。以正倒根 $\lambda_1=1>\lambda_2>\cdots$ 定义
$$
   \pi_j(E)=D_{v|_E}\log\lambda_j(v),\qquad
   \mathcal S(E)=\sum_{j\ge2}\frac{\lambda_j^2}{1-\lambda_j^2}
                                    \pi_j(E).
$$
每个 $\pi_j$ 为概率，$\pi_1=\pi$。可先对固定有界位置函数的简单分片读导数，正密度用包含单调及单根处的隐微分即可。总量有限，因 $\sum_j\lambda_j^2=G(v,v)/2$，$G$ 为真空二点型。

定义 $L^2(d\pi)$ 上的对称型
$$
          \langle a,\mathcal C b\rangle_\pi = D^2 F(v)[av,bv] .
$$
则 $\mathcal C$ 半正定、迹有限、消去常数，任一可测 $E$ 有
$$
  \boxed{\qquad
     \operatorname{Tr}(\mathbf1_E\mathcal C\mathbf1_E)
                           =4\mathcal S(E)-\pi(E).
  \qquad}                                                          \tag{1}
$$
特别 $\mathcal S(E)\ge\pi(E)/4$。若 $\mathcal I$ 是有限可测分割且 $E$ 是其中若干胞的并，则
$$
 \boxed{\quad
   4\mathcal S(E)-\pi(E)
       =\sum_{I\subseteq E}
          \frac{D^2F(v)[v_I,v_I]}{\pi(I)}
           +\sum_{I\subseteq E}
          \frac{D^2 M(v)[v_I,v_I]}{A\pi(I)} ,
       \qquad v_I=v|_I .
   \quad}                                                         \tag{2}
$$
两和均逐项非负，均只取 $\mathcal I$ 中正质量胞。第一和是将该迹压到胞常值方向所得，第二和精确读出损失。**即使不用合并，(2) 也成立**。这两式没有大排名截断，也没有用 $1-\lambda_2$ 的一致下界。

## 径向磁化的常数项

令 $q_a=-D_a\log M$，写
$$
      r(a)=\lim_{t\uparrow1}\left(q_a(t v)-\frac{\alpha(a)}{1-t}\right)
        = \frac{D^2M(v)[v,a]}A-\frac{\alpha(a)}{2A}D^2M(v)[v,v].
$$
对 $a=v|_E$，
$$
       \boxed{\qquad r(v|_E)=-\tfrac12\pi(E)+2\mathcal S(E).\qquad} \tag{3}
$$
事实上 $M(tv)=\prod_j(1-t^2\lambda_j^2)$，体窗次二次增长排除二次指数因子。对 $v$ 作 $v+s v|_E$ 的变动，固定 $0<t<1$ 时可对各对数项求导。原倒根的相对改变量至多 $|s|$，由单调和齐次，故差商尾受固定倍的平方尾支配。这样
$$
          q_{v|_E}(tv)
           =\sum_{j\ge1}\frac{2t\lambda_j^2}{1-t^2\lambda_j^2}\pi_j(E).
$$
首项的系数为 $(1-t)^{-1}-(1+t)^{-1}$，余项逐行送 $t\uparrow1$ 给 (3)。

## 隐微分与位置对角线

$M(u/F(u))=0$ 在所取根的解析芽上成立。两次求导，$D^2 F(v)[v,\cdot]=0$，得到
$$
 \boxed{\quad
   D^2 F(v)[a,b]
      =\alpha(a)r(b)+\alpha(b)r(a)-D^2 M(v)[a,b]/A .
       \quad}                                                      \tag{4}
$$
置 $a=b=v_I$，除以 $\pi(I)$ 即得 (2)。首根凸性在由 $v$ 支配的实变分上给半正定。$D^2 M(v)$ 的分离点核非负，由根上距离稿第三行的号沿单根传递，亦可在根前用 $G_{xy}M+D^2_{xy} M\ge0$ 再到根。

对每个固定 $v$，核 $D^2_{xy} M(v)$ 连续延到对角且对角值为零。确实在[合并稿的普通场 (3)](../virial/diagonal.md)只取乘回分母后的式子，
$$
      D^2_{xy} M(v)+G_{xy}M(v)\longrightarrow0 \qquad(y\to x).
$$
用 $iv$ 替代实源时零场每阶矩的配对余项相同，绝对值仍由 $(G*v)(x)(G*v)(y)\exp(G(v,v)/2)$ 上盖，体窗的二点卷积有同一局部一致可积性，故无需除以可能为零的配分。$M(v)=0$ 消去第一配对。分离点连续性与一次导数同样由 Wick 去管得到。于是 $r_x$ 在紧集连续。

记 $d(x,y)=D^2_{xy}M(v)/(A\alpha_x\alpha_y)$，则 $\mathcal C$ 的连续核为
$$
       C(x,y)=r_x/\alpha_x+r_y/\alpha_y-d(x,y),
            \qquad d(x,x)=0 .                                      \tag{5}
$$
有限分割的胞平均投影逼近恒等，压缩迹趋于 $\int_E C(x,x)d\pi(x)$，由一致连续性可取网宽趋零的嵌套分割及其与 $E$ 的交。对半正定算子，这就是所求迹，代入 (3) 得 (1)。同式给 $2d(x,y)=C(x,x)+C(y,y)-2C(x,y)$。另由根上距离 (2)，$d$ 本身满足三角式。在实现格上对三组分离位置取到根的剂量，法向和两点标记以同一格磁单位传回，正分母先乘回再缩点即可。也可只用平方 Hilbert 距离的平方根三角式，后文对固定条数的链两者均足够。
