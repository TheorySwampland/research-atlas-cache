# 不用联合谱的径向积分

采用 [08 联络型 (1)–(8)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)、[08 联合谱排除稿的 (3)](../../20261211-ising-c4-08-even-spectrum/helicity/exclude.md)、[06 的三变量余项](../../20261211-c4-06-exterior-response/scalar/triple.md)和[去相位导数](speed.md)共同使用的候选前提。这里沿用伸缩不变概率。下文**不要求角算子和联络强对易**，亦不要求联络为自伴算子。目的在于保留前述排除稿的若干径向等式，尚未得到该稿在联合谱下的最后不等式。

## 记号与结论

长度为 $\lambda=\Lambda>0$，$t=\log\lambda$，$p=-i\partial_t$。按 [08 联络稿](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)，角重数空间上有非负自伴算子 $A$ 和 Hermitian 型 $C$，置 $X=A-I/4$，内积第二槽线性。在 $dt$ 空间上把角型读作积分。写
$$
  a=\pi D/4,\qquad B=\langle Z,\nu(1)Z\rangle,\qquad
     V=\|M\nu(1)Z\|^2,\qquad F=F(1,0,-1).
$$
其中 $D$ 是剪切质量系数。令
$$
 \begin{gathered}
    z(t)=\lambda^{1/2} Z_1(\lambda),\qquad
          d_*=\sqrt{\pi/2}\,d,\quad d=u_t(1)\ \text{为 08 的尾向量},\\
    u(t)=z(t)-e^{-t/2}d_*=-\lambda^{1/2}v_1(\lambda),\qquad
       w(t)=e^t z(t),\qquad b(t)=e^{2t} z(t),\\
           H(t)=2\lambda^{1/2}(\mathscr R(1)\nu(1)Z)(\lambda).
 \end{gathered}
$$
$z$ 本身只在紧带使用。$u,w,b$ 都在 $L^2(dt)$，而且有任意阶 $p$ 导数。则下表两列分别是 $X$ 的对角和 $C$ 的实交叉项。
$$
 \boxed{
 \begin{array}{c|cc}
        f & X(f,f)&2\Re C(pf,f)\\ \hline
        u & 3B & -B\\
        p u &16F-3B/4 & B/4-12F\\
        w &6V-16F &12F-2V
 \end{array}}
                                                                    \tag{1}
$$
并有
$$
 \boxed{\quad
     -H=\big(X+2(p+i)C\big)u,\qquad
                 \|H\|^2=8B-4V\le4B .
       \quad}                                                       \tag{2}
$$
第一式先在角型域的反对偶中成立，其整个右侧有通常二次向量代表。未把 $Xu$ 或 $Cu$ 单独当成通常二次向量。因 $\Re\langle u,H\rangle=-2B$，若能对允许的径向波在 $B>0$ 时证明
$$
         \left\|\big(X-I+2(p+i)C\big)u\right\|>\|u\| ,               \tag{3}
$$
即与 (2) 矛盾。这个条件尚未取得。左边包含联络的作用，仅对 $A$ 分谱后把 $C$ 当乘子是不允许的。

## 两个移位的型方程

记 $\mathcal Q(\zeta)=\zeta^2+2\zeta C+A$。在对数坐标中，物理波是 $\lambda^{1/2}v(t)$ 时，质量平方对应 $\mathcal Q(p)v$，以 $\lambda^2dt$ 作通常二次范数的体积权。调和近似给 $M^2 Z_1=-Z_1,\ M^2Z=0$ 于每个正紧长度带。确实用 [02 调和近似](../../20261211-ising-c4-02-entropy/harmonic.md#调和近似) 与支在该带的质量型测试配对，源在小于该带处消失。局部质量图收敛可先乘一个在此带取一的长度光滑紧截断。用联络稿的长度交换式，截断后平方范数按同一调和近似法处理，因截断和导数均离开源。这也给任意带内的局部质量型域。

分别将 $v=e^{-t}u$ 和 $v=e^{-2t}w$ 放入方程，并使用 $e^{jt}p e^{-jt}=p+ij$，得
$$
                 \mathcal Q(p+i)u=-b,\qquad
                 \mathcal Q(p+2i)w=-e^{2t}w .                       \tag{4}
$$
这里 $u$ 来自 $Z_1-Z$，$w$ 来自 $Z_1$。右端都有任意阶对数导数在 $L^2(dt)$ 内。对 $u$ 本身，$v_q$ 的质量分式在 $q=1$ 附近是通常图外的普通二次全纯波，长度伸缩把 $q$ 导数换成 $t$ 导数。$w,b,e^{2t}w$ 用同一伸缩及 [02 的参考长度式 (3)](../../20261211-ising-c4-02-entropy/contact.md)，在小复盘内取正实部使大长度指数衰减，带正长度幂后在小端可积。这给前述 $p$ 正则性。由于 $\mu(\{0\})$ 消灭两个真实剪切标签，而零长度上此乘子为一，$v_q$ 在 $\lambda=0$ 上无范数损失。

说明 (4) 可以在全轴取下文的型配对。对 $f=u,w$，任意 $p^n f$ 在紧 $t$ 带是局部角型域向量。先对紧支长度截断用[联络稿的式 (1)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)，以及
$\|\sqrt{A}\,h\|\le\sqrt{\mathcal Q(\xi)(h,h)}+|\xi|\|h\|$。
这给 $n=0$。在带内保持余量作平移差商，方程仍成立且右端差商在普通二次范数内一致有界。具体地，对 $y$ 满足 $\mathcal Q(p+ij)y=k$，用紧支实截断 $\chi$ 的 $\chi^2y$ 测试，取实部，
$$
        \mathcal Q(p)[\chi y]=
           \Re\langle\chi y,\chi k\rangle+j^2\|\chi y\|^2+
                    \|\chi' y\|^2
                        +2j\int \chi\chi'\|y(t)\|^2dt .             \tag{5}
$$
末项来自 $2ij p$，$2ij C$ 的实部为零。截断测试由紧支光滑角型域张量逼近合法。因普通范数中任意阶差商有界，(5) 及弱紧性先给 $n=1$，再迭代。最后对各固定阶将 $\chi$ 取为 $[-L,L]$ 上的一、导数一致有界的穷尽，得到全轴的 $\sqrt A\,p^n f$ 有界。所有以上配对均可先取紧截断再解除。特别涉及 $A,C$ 的和式只需型域，$C$ 在 $\sqrt A$ 图中连续。

## 输入的标量积分

用 $\lambda^{1/2} v_q(\lambda)$ 的长度换元与[02 双动量稿末式](../../20261211-ising-c4-02-entropy/pairing.md)，得
$$
        \langle u(\cdot+s),u\rangle=2a\operatorname{sech}(s/2).
$$
故
$$
          \|u\|^2=2a,\qquad \|pu\|^2=a/2,\qquad
          \|p^2u\|^2=5a/8 .
$$
另由 [06 的两个二阶核 (2)](../../20261211-c4-06-exterior-response/scalar/triple.md#两个二阶核)、[导数 (2)](../../20261211-c4-06-exterior-response/scalar/residue.md#第二个投影)及[两次差式 (2)](../../20261211-c4-06-exterior-response/scalar/variance.md#两端与一阶距离)，
$$
 \begin{aligned}
       \|w\|^2=a,\quad T:=\|pw\|^2=\tfrac34a-4F,\qquad
       \|b\|^2=Y:=3a+8F-4V,\quad
       \int e^{3t/2}\langle d_*,z(t)\rangle dt=2B .
 \end{aligned}                                                      \tag{6}
$$
这里导数稿给 $\|\Lambda v'_1\|^2=T+a/4$，最后一式是 $\langle Z,\kappa Z_1\rangle$。

由 $u=z-e^{-t/2}d_*$ 和一次至三次分部积分，得
$$
 \begin{array}{ll}
     \Re\langle u,b\rangle=a-2B,&
             \Im\langle pu,b\rangle=-a+B,\\
     \Re\langle p^2u,b\rangle=T-a+B/2,&
             \Im\langle p^3u,b\rangle=a-3T-B/4 .
 \end{array}                                                        \tag{7}
$$
验证时 $\int e^{2t}\|z'\|^2dt=T+a$，以 $\Re\langle z'',z\rangle$ 和 $\Re\langle z''',z\rangle$ 乘 $e^{2t}$ 积分，依次得 $a-T$ 和 $3T-a$。分部可加带宽趋于无穷的光滑截断，边项按 (6) 及导数的二次可积性消失。

## 取四个配对

设 $\mathcal Q(p+ij)f=-k$ 如 (4)。与 $f,pf$ 配对，第一式取实部，第二式取虚部，得
$$
 \begin{split}
    \|pf\|^2+2\Re C(pf,f)+A(f,f)-j^2\|f\|^2
                  &=-\Re\langle f,k\rangle,\\
        2j\|pf\|^2+2j\Re C(pf,f)
                  &=-\Im\langle pf,k\rangle .
 \end{split}                                                        \tag{8}
$$
对 $f=u,pu$ 可分别取 $k=b,pb$，均 $j=1$。用 (7) 及三个已知范数得到 (1) 前两行。对 $f=w$ 取 $k=e^{2t}w$，$j=2$。相应右端为 $-Y,Y$，得 $2\Re C(pw,w)=Y/2-2T$，$A(w,w)=4a+T-3Y/2$，即 (1) 末行。

最后由[去相位稿 (3)](speed.md#换轴后的有理项)，$R_1=v_1-v'_1+v''_1/2$，在 $dt$ 表示中二倍此波正是 $(p^2+2ip-3/4)u$。因而 $H=b+(p^2+2ip-3/4)u$。以 (4) 代入即得 (2)。范数用换轴酉与 $\|N_1\|^2$；第一行和 (7) 还给 $\Re\langle u,H\rangle=-2B$。

## 核验与缺口

表 (1) 与[去相位稿 (1)](speed.md#结论) 共同给 $2\Re C(pu,u)<0$ 和 $2\Re C(p^2u,pu)<-B/2$ 于 $B>0$，所以仅排除联络为零已可排除泄漏。尚未由联络的形式上盖及角向量方程证明 (3)。
