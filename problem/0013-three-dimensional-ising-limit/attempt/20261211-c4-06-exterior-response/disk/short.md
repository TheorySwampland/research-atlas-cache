# 短长度与有限静止自旋的交空间

Lacia，ising-06。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的实际磁切线 $X$。用[两截锥实交 (1)–(3)](intersection.md)、02 [截锥剖面][profile]与[点源 (2) 的方向多项式][source]、t16w [磁谱][scalar]、08 [实空间递推 (1)][compact]、t16x [欧氏替身 (2)][selection]、t16y [任意固定角阶 (1)][spin]及所列候选前提。尤其沿用真实磁网和增广网在菱形上的识别。以下是对 12 同轴问题的有限自旋回答。02 的方向多项式本身不要求点源，下文在正长度短带上用有限宽的截锥替换点源的剖面不动性。

## 低质量首项

采用 $u=t-x,\ v=t+x,\ 4ab=k^2+M^2$。在正质量内部空间上，$M$ 是质量，$S$ 是静止自旋，$\Lambda^2=\mu(x^2)$ 是内部位置方差，$\Phi=J1$ 是磁质量列，$g(r)=\sqrt{K_X(r)}$，$h(L)=g(1/L)/\sqrt L$。给定整数 $j\ge2$，令 $\Pi_{r,j}$ 投影到**闭子空间的交**
$$
  \mathcal U_{r,j}=\{\text{磁翻号奇}\}
      \cap\operatorname{ran}\mathbf1_{\{0<M,\ |S|\le j\}}
      \cap\operatorname{ran}\mathbf1_{\{\Lambda\le r\}} .
$$
存在 $\eta>0$ 和仅依赖于 $j$ 及共同前件的 $C_j$，使每个 $r>0,\ w\in\mathcal U_{r,j}$ 有一个与 $R$ 无关的复线性系数 $c_X(w)$，对全部 $R\ge r$ 都有
$$
 \boxed{\begin{aligned}
     |c_X(w)|&\le C_j\|w\|/h(1/r),\\
     \|\mathbf1_{\{0<M\le1/R\}}(w-c_X(w)\Phi)\|
         &\le C_j (r/R)^\eta
                    \frac{h(1/R)}{h(1/r)}\|w\|.
 \end{aligned}}                                                    \tag{1}
$$
允许较小的自旋带，特别可将零自旋归入 $j=2$。$\eta$ 可取小于一和角阶稿共同余幂的固定正数。常数不对 $j$ 一致。没有将两个锐投影复合。

## 正长度的一侧

先取楔内部实结构下的实 $w$。对基准光轴，取实窗 $h_0(v),f_0(y)$，都光滑且支在 $(-r,r)$，考虑
$$
         Z(b,k)=(ib)^j\widehat h_0(b)\widehat f_0(k)w .
$$
这是普通向量，测度 $db\,dk/b$。置 $d=4r$，沿本轴在 $u=0$ 上取剖面 $g_0(y)=-d+y^2/d$。该截锥为 $u<0,\ (u+d)(v+d)>y^2,\ u>-d$，对区为 $u>0,\ (u+d)(v+d)<y^2$。按剖面与楔模公式有
$$
                 Z\in K(W_{g_0}) .                                  \tag{2}
$$
确实反移剖面，即在横位置 $Y$ 与长度的联合表示上乘
$$
             \exp\{ib(d-(Y^2+\Lambda^2)/d)\}.
$$
纵窗平移后全在 $v>0$，因 $|Y|,\Lambda\le r$。以 $Y$ 的实 Fourier 逆像坐标读取，楔反酉给内部共轭，长度谱保持该实结构。普通楔的实性由正半轴实纵窗的 $j$ 次导数给出，或将平移量在有界段以实阶梯逼近后用 $0<\arg b<\pi$ 的半圈公式。$j\ge1$ 消去 $b=0$ 处的积分问题。对反侧 $u>0$ 的截锥，剖面取 $d-y^2/d$，同理用负半轴，得到相反实性。

令 $n$ 为任意空间单位方向，$b_n=(p^0-\mathbf p\cdot n)/2$，光轴取随 $n$ 转过的标架，同一 $w$ 在各自标架使用。令 $f$ 为支在单位菱形的非负实光滑概率窗，对空间绕心转动不变，$f_r(x)=r^{-3} f(x/r)$。有
$$
       Z_n(f_r)(p)=(ib_n)^j\widehat f_r(p)w,\qquad
       \|Z_n(f_r)\|\le C_j r^{-j-1/2}\|w\| .                        \tag{3}
$$
范数上盖只需对每个质量积分 $C_N(p^0)^{2j}(1+rp^0)^{-N}d^2\mathbf p/p^0$。将 (2) 两窗缩成零点的近似单位，再对共同平移以 $f_r$ 涂抹，由这个上盖强收敛到 (3)。

取原点为心半径 $8r$ 的盘，按实空间交稿的两外区
$$
  O_+=\{t-x>8r,\ |\mathbf x|>|t+8r|\},\qquad
  O_-=\{t+x<-8r,\ |\mathbf x|>|t-8r|\}.
$$
任意紧含于 $O_+$ 的有限局域自伴测试，整个定位均在 (2) 的对区内，允许沿任意 $p\in\operatorname{supp} f_r$ 平移源点，并允许方向在基准轴某个开弧内改变。因为相对 $u$ 严格为正，而 $p-de_0$ 在 $-8re_0$ 的严格未来，测试点不在前者的因果未来。对 $O_-$ 用相反方向附近的弧及负半轴实性。因而各自配对的虚部在相应开弧上为零。

由 [02 方向多项式][source]，$n\mapsto Z_n(f_r)$ 是至多 $j$ 阶的三角多项式。故前述虚部在全圆上皆为零。由局域生成与两截锥实交，每个 $Z_n(f_r)$ 都属于半径 $16r$ 的真盘实空间 $V_{16r}$。这里只在一侧使用同轴定位，跨外区用开弧延拓，未将同轴两份实空间之交当成盘。

## 最高空间角

记 $D$ 为普通时间能量，$P_\pm$ 为绕时间轴旋转的角频 $\pm j$ 投影。对 $z\in V_s$ 且磁翻号奇，有
$$
 \begin{aligned}
   |c_\pm(z)|&\le C_j\,s^j\|z\|/g(s),\\
   \|\mathbf1_{\{D\le 3/R\}}
       (P_\pm z-c_\pm(z)\Xi_\pm)\|
      &\le C_j (s/R)^{j+\eta}g(R)\|z\|/g(s),\qquad R\ge s .          \tag{4}
 \end{aligned}
$$
这里 $\Xi_\pm$ 取单磁 $(ib_n)^j\Phi$ 关于轴角的相应最高 Fourier 分量，作为参考方向取 $n=(1,0)$。这两枚向量均为相应空间调和导数的非零常数倍。$P_\pm$ 的号和 Fourier 提取号约定一致。

说明从欧氏到真盘的步骤。按 08 [偶极递推][dipole]的做法，先对有界自伴局域算子取欧氏替身，对替身投影到同一角频及翻号奇，绕时间轴的投影保持所在欧氏球，范数不增。由 [t16y 角阶 (1)][spin]，与远平面的一切测试配对后得到 $e^{-RD}$ 版本的 (4)，此时 $\|z\|$ 换成算子范数。只需复系数，无需另证其实性。$\|e^{-RD}\Xi_\pm\|\asymp_j R^{-j}g(R)$ 由单磁谱在 $|\mathbf p|\asymp R^{-1}$ 的积分和高端快降得到，因而系数唯一。固定倍内的半径比直接放大常数。

对任意实空间输入，按[一次分解 (1)][compact]取 $N>j+\eta+\beta$ 及 $\epsilon 3^{j+\eta+\beta}<1/2$，$\beta<3/4$ 为磁滑动上幂。各次在半径 $3^l s$ 分解，先留翻号奇，最后投影角频，因投影和 $D$ 交换，余项不增。系数按 $(\epsilon 3^{j+\beta})^l$ 可和，估计误差按 $(\epsilon 3^{j+\eta+\beta})^l$ 可和，$R$ 以上的尾用普通范数及参考导数上盖。即得 $e^{-RD}$ 版本，在所取能带乘回 $e^{RD}$ 得 (4)。

## 从两个最高角读回全部静止自旋

在正质量壳上取 $E=p^0,\ p=|\mathbf p|$，先旋成 $\mathbf p=(p,0)$，写 $n=(\cos\theta,\sin\theta)$。在静止标架中，$j$ 次多项式对有号自旋 $k$ 的系数除共同相位和 $(i/2)^j$ 外为
$$
   (E-p\cos\theta)^{j-|k|}
   (E\cos\theta-p+i\operatorname{sgn}(k)M\sin\theta)^{|k|}.
$$
这正是方向多项式公式对共线推进的代入。故 $\pm j$ 两项的绝对值为
$$
        4^{-j}p^{j-|k|}
                     (E\pm\operatorname{sgn}(k)M)^{|k|}.            \tag{5}
$$
在 $1/R\le p\le2/R,\ 0<M\le1/R$，每行至少一项不小于 $4^{-j}R^{-j}$，且 $E\le3/R$。不同静止自旋正交。对 $k=0$ 的整行两项都可用，且单磁也在该行。

将 (4) 施于 (3)，取 $s=16r$。在上述壳带上 $|\widehat f_r-1|\le C r/R$，当 $R\ge C_0 r$ 可除去 $\widehat f_r$。对零自旋行只用正角，取 $c_X(w)=c_+(Z_n(f_r))$。在参考项去窗另付 $C(r/R)|c_X(w)|h(1/R)$ 的内部误差。其余行按 (5) 取两角的平方和。外壳测度每个质量有 $\int d^2\mathbf p/E\asymp1/R$，故得
$$
 \begin{aligned}
   |c_X(w)|&\le C_j r^{-1/2}\|w\|/g(r),\\
   \|\mathbf1_{\{0<M\le1/R\}}(w-c_X(w)\Phi)\|
      &\le C_j R^{j+1/2}(r/R)^{j+\eta}
              \frac{g(R)}{g(r)}r^{-j-1/2}\|w\|
              + C_j(r/R)|c_X(w)|h(1/R).
 \end{aligned}
$$
这给 (1)。固定半径比直接用普通范数。系数唯一由低质量累计的固定倍下界给出。内部实结构保持短长度和绝对自旋条件，分实虚两部得到复线性版本。

## 磁热波

对 $0<r\le1$，有
$$
          \|\Pi_{r,j} J[e^{-m^2/2}]\|\le C_j/h(1/r).                \tag{6}
$$
用 (1) 在单位带及 $2^l\le1/r$ 的各带与热波配对，以指数尾求和即可。更有逐切线版本。若 $v_t=J[e^{-m^2/(2t^2)}]$，对全部 $t,\ell>0$ 有
$$
   \|\Pi_{\ell,j} v_t\|\le C_j h_X(t)^2/h_X(1/\ell).                 \tag{7}
$$
当 $t\ell\ge1$ 直接用普通范数和尺度比较。当 $t\ell<1$，单位带改为 $M\le t$，在 $2^l t$ 的带上取 $R=(2^l t)^{-1}$，小于 $\ell$ 时用普通范数即可。每带多付至多 $C 2^{2l(\beta-1/2)}$，指数可和。

因此若同一条实际切线上有 $t_i\downarrow0$、常数 $B,C>0$，并对每个整数 $\ell\ge1$ 有 $j(\ell)\ge2$ 使 $C_{j(\ell)}\le C e^{B\ell}$ 且
$$
   \operatorname{dist}\big(\mathbf1_{\Lambda\le\ell}v_{t_i},
                            \mathcal U_{\ell,j(\ell)}\big)
                     \le C e^{B\ell}h_X(t_i)^2                      \tag{8}
$$
对所有 $i$ 成立，则 t16w [红外检验 (2)][residue]可用，故低质量首项不能在全部伸缩下全一。事实上投影到交空间时可删去 $\mathbf1_{\Lambda\le\ell}$，而 $1/h_X(1/\ell)$ 至多多项式。由 (7)–(8) 在整数段求和，对任意 $b>B$ 得 $\|e^{-b\Lambda}v_{t_i}\|\le C_b h_X(t_i)^2$。这里不需将磁权平均的二点纯幂换成逐切线的纯幂。

(8) 尚未取得。全一若成立，只能据此推断相对真交空间的距离失控。不能直接说静止自旋谱逃向无穷，因为两投影的夹角也可能退化。特别是先截长度再截自旋的向量通常不在 $\mathcal U_{\ell,j}$。同一零面上的一般定位反测见 t16w [分离双团](../../20261211-conformal-locality/disk/cluster.md)及[平行位移](../../20261211-conformal-locality/disk/parallel.md)。

[profile]: ../../20261211-ising-c4-02-entropy/review/orbit.md
[source]: ../../20261211-ising-c4-02-entropy/front/source.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
[compact]: ../../20261211-ising-c4-08-even-spectrum/screen/compact.md
[selection]: ../../20261211-ising-kac-fold/modular/selection.md
[spin]: ../../20261211-scale-rigidity/mirror/spin.md
[dipole]: ../../20261211-ising-c4-08-even-spectrum/screen/dipole.md
[residue]: ../../20261211-conformal-locality/light/residue.md
