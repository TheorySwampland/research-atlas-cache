# 改变两份实切面时的消项

Lacia，ising-12。固定三维最近邻、精确临界、零场、无限体积自由态的任意一枚实际磁切线 $X$。采用[两份截锥因子 (1)–(5)](../strip.md)、[双变量角窗 (2)](../limit.md#双变量角窗)、[夹角下盖 (1)](corner.md#单个参数先靠边)及其候选输入。坐标和半径同夹角稿，取 $p=1-t/R^2$，$\Re t>0$，$|q|<1$ 固定。以下优化所有包含这个盘的实楔，再考察两份切面的夹角均在 $1/R$ 尺度时保留两份截锥的比较。

## 普通实楔

写 $z=((p+q)/2,i(p-q)/2)=d+ie$，$d,e$ 实。时空点在盘心坐标为 $(0,-Rz)$。对水平单位方向 $n$ 及其正转直角 $v$，用任意推进量 $S=\sinh\beta$，$C=\cosh\beta$，写
$$
       X=CR+n\cdot x,\qquad T=C t_{\rm phys}+S v\cdot x,
                 \qquad Y=C v\cdot x+S t_{\rm phys}.
$$
此处 $x$ 是盘心坐标的空间向量，故 $W'=\{X>|T|\}$ 两侧恰支撑两顶点。任意包含盘的实楔，其两个朝内零法向可分别归一为光速一后，取空间方向的中线和半夹角，即为上式两面再作各自外平移。若有外平移，先收缩到此支撑楔，可给不弱的下盖。

楔四分之一次幂把点送到 $(iX,iT,Y)$。记 $a=Cn$，$|a|\ge1$。虚时间距平方除以 $R^2$ 为
$$
   F(a)=a^T A a-2a\cdot d+|d|^2,\qquad
       A=(1-|z|^2)I+dd^T+ee^T.                                    \tag{1}
$$
确实为 $(C-n\cdot d)^2-S^2(v\cdot d)^2-C^2(v\cdot e)^2$。该延拓在双圆盘内留在前管。对此，先取 $a$ 的方向为第一轴，记旋转的参数 $p',q'$，则
$$
    F(Cn)-F(n)=(C-1)\big[(C+1)(1-|v\cdot z|^2)-2n\cdot d\big].
$$
为避免预设括号有号，直接用两参数在闭圆周时 $z=e^{i\gamma}h$、$h$ 实单位，此时 $F(a)=(a\cdot h-\cos\gamma)^2$，虚时间分量非负。开双圆盘内按两个角的 Poisson 平均落在闭前锥内。因虚时间向量在原点严格在开前锥，两个 Poisson 核都有正下界，故开双圆盘内始终在开前锥。

当 $p=1$ 时令 $\lambda=(1-|q|^2)/4$。有 $F(e_1)=0$，
$A e_1-d=\lambda e_1$，$A\ge2\lambda I$，故
$$
     F(a)\ge\lambda\big(|a|^2-1+|a-e_1|^2\big).
$$
在实际 $p=1-t/R^2$ 下，$A,d$ 改变 $O_{q,t}(R^{-2})$。于 $e_1$ 处展开，线性误差由正二次项吸收，得
$$
  \inf_{|a|\ge1}R^2 F(a)
       =R^2 F(e_1)+O_{q,t}(R^{-2})
       =\Re t\,(1-\Re q)+O_{q,t}(R^{-2}).                          \tag{2}
$$
因而单独对普通实楔优化，给出的下盖仍为 $K_X(2\sqrt{\Re t\,(1-\Re q)})$。在[模矩参数 (1)](sector.md#同一条磁波)下，根内是 $r\cos\theta(r\cos\theta+L\sin\theta)$。先对固定 $L$ 取零角一阶，损失除以 $2\theta$ 为 $-LK_X'(2r)/2$，随 $L$ 线性发散。

## 两个实切面各自偏转

现在取
$$
    n=(\cos\phi,\sin\phi),\quad \phi=\mu/R,\quad S=\sigma/R,
                             \qquad \mu,\sigma\in\mathbb R
$$
固定。两个角度参数允许独立改变两侧零法向的一阶。分别用
$W'\cap V_+(a_R)$、$W'\cap V_-(b_R)$，其中
$$
      a_R=(-CR,CR,-\sigma),\qquad b_R=(CR,CR,\sigma)
$$
是原盘顶点在新标架的坐标。它们为含盘的截锥。按[横向大推进](../strip.md#共向极限)在楔模四分之一次幂后将 $U=T-Y$ 除以 $R$，$V=T+Y$ 乘 $R$，再将 $V$ 实平移 $-\mu R$。此同一酉变换用于整个条带和两份左因子。

先看中线值。置 $p'=e^{i\phi}p$，$q'=e^{-i\phi}q$，用上节的 $(iX,iT,Y)$ 得
$$
 \begin{aligned}
 U&=i[C-(p'+q')/2+C(p'-q')/2]\longrightarrow i(1-q),\\
 V&=iR^2[C-(p'+q')/2-C(p'-q')/2]-\mu R
           \longrightarrow i\left(t+\mu^2/2+\sigma^2(1+q)/4\right),\\
 X'&=\sigma(p'-q')/2\longrightarrow\sigma(1-q)/2 .
 \end{aligned}
$$
这些极限落在前管，亦可用下列横向 Gaussian 的可积性直接核验。以 $Y_0$ 表与 $X'$ 同向的横谱位置，$u$ 表 $V$ 的动量，$\eta=\Psi(i(1-q),it,0)$ 采用光坐标顺序。对应极限磁波为
$$
       \eta_{\mu,\sigma}
          =e^{u(\sigma Y_0-\sigma^2/2-\mu^2/2)}\eta .              \tag{3}
$$
确实横向指数从 $-uY_0^2/(1-q)$ 改为
$-u(Y_0-\sigma(1-q)/2)^2/(1-q)$，再乘 $V$ 引入的一项即得。$2\Re(1/(1-q))>1$，故完成平方后仍有严格余量。

对 $j=+1,-1$，原截锥的荷轴方向是 $(1,j,0)$，横移量 $-j\sigma$，曲率 $1/(2CR)$。写 $C_R=\cosh(\log R)$，$S_R=\sinh(\log R)$。推进与实平移后，单位时间的轴是 $(1,j/C_R,S_R/C_R)$。取横方向 $(S_R/C_R,-j/C_R)$，平移点
$$
      (-j\sigma S_R-\mu R/2,0,-j\sigma C_R-\mu R/2)
$$
的横分量为 $\sigma+j\mu R/(2C_R)\to\sigma+j\mu$，所处零面的偏移为 $-\mu R(1-S_R/C_R)/2\to0$。沿轴平移不改全线积分。因 $C_R/(2CR)\to1/4$，按方向连续性和有限平移的强连续性，两份乘曲率的光荷在强预解意义下趋于
$$
        A_j=\tfrac u4\big((Y_0-\sigma-j\mu)^2+\kappa\big).
$$
这两份极限强对易。用[两因子论证](../strip.md#两个因子)，谱截断取 $A_++A_-$ 的 $[0,N]$，其余不变。合并后的下盖向量满足恒等式
$$
  \boxed{\qquad e^{A_++A_-}\eta_{\mu,\sigma}
                      = e^{u(Y_0^2+\kappa)/2}\eta .\qquad}         \tag{4}
$$
所以两角偏转得到相同的有限表 Gram 下盖，在[真实角谱 (2)](../limit.md#双变量角窗)下两份均取等。这里的比较保留整份向量，包括热指数的线性项和平方项。仅由此类实切面在上述尺度的改变，不能把 $\kappa$ 从 $Y_0$ 的消项里读出另一条条件。
